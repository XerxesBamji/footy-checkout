# Odd one-off questions, run by build.py after groups.py. To add one: idea(kind, title, {player: number}).
# Kinds only matter for variety: the game will not deal the same kind again for a few goes.
IDEAS=collections.Counter();TITLE=set()
def idea(kind,title,d,low=300):
    d={int(i):int(v) for i,v in dict(d).items() if v>0 and i in P and P[i]['rows']};t=sorted((v for v in d.values() if v<=180),reverse=True)
    if len(t)<30 or sum(t[:30])<low: print('too thin:',title,len(t),sum(t[:30]));return
    assert title not in TITLE;TITLE.add(title);TABLES[f'x|{kind}|{title}']=d;IDEAS[kind]+=1
def fun(name,ids):
    ids={i for i in ids if i in P and P[i]['rows']};n=sum(hasPL(i) for i in ids)
    if n<30: print('too few:',name,n);return
    GROUPS['fun'][name]=ids

# ---- every Premier League season of every player: the main source, then career tables for the rest
SE=[(i,t,y,a,g_) for i,t,y,a,g_ in q[q.c=='PL'].groupby(['player_id','team_id','ys'])[['nb_on_pitch','goals']].sum().reset_index().itertuples(index=False)]
short_=[]
for i,k in {**{i:k for k,i in WTITLE.items()},**{i:next((k for k in BOX if re.sub(r' \(.*','',k)==nm),None) for nm,i in hand.items() if i not in WTITLE.values()}}.items():
    c_=career(CAREER.get(k) or []) if k else None
    if c_: SE+=[(i,t,y,a,g_) for (t,y),(a,g_) in c_[0].items() if a]
    else: short_.append(P[i]['nm'])
print('no season-by-season record for',len(short_),short_[:12])
def tally(w,col):
    d=collections.Counter()
    for r in SE:
        if w(*r): d[r[0]]+=r[col]
    return d
def both(kind,title,w,goals=True):
    idea(kind,'Premier League appearances '+title,tally(w,3))
    if goals: idea(kind,'Premier League goals '+title,tally(w,4),200)
BD=dict(pr[['player_id','date_of_birth']].dropna().itertuples(index=False))
BD={i:tuple(int(x) for x in str(v)[:10].split('-')) for i,v in BD.items()}
for k,(d,_,_) in WIKI.items():
    i=WTITLE.get(k) or hand.get(k)
    if i is not None and len(d)==3: BD[i]=tuple(d)
age=lambda i,y:y-BD[i][0]-((8,1)<BD[i][1:]) if i in BD else 99 if i not in P or not P[i]['yr'] else y-P[i]['yr'] # on 1 August
both('age','in seasons they began as a teenager',lambda i,t,y,a,g_:age(i,y)<20)
both('age','in seasons they began aged 17 or under',lambda i,t,y,a,g_:age(i,y)<18,False)
both('age','in seasons they began aged 30 or over',lambda i,t,y,a,g_:30<=age(i,y)<60)
both('age','in seasons they began aged 34 or over',lambda i,t,y,a,g_:34<=age(i,y)<60)
for n in (21,24,27): idea('age',f'Premier League goals in the season they began aged {n}',tally(lambda i,t,y,a,g_:age(i,y)==n,4))
for a_,b_,n in ((1992,2000,'in the 1990s'),(2000,2010,'in the 2000s'),(2010,2020,'in the 2010s')): both('era',n,lambda i,t,y,a,g_:a_<=y<b_)
now={t for t in p[(p.competition_id=='GB1')&(p.season_name=='25/26')].team_id};inpl=lambda t,y:t in now if y==2025 else y in INPL[t]
champ={(tid[k],y+1992) for y,k in enumerate(PLW)}
both('fate','for clubs that went down that season',lambda i,t,y,a,g_:not inpl(t,y+1))
both('fate','for newly promoted clubs',lambda i,t,y,a,g_:y>1992 and not inpl(t,y-1))
both('fate','in title-winning seasons',lambda i,t,y,a,g_:(t,y) in champ)
seas=collections.defaultdict(set)
for i,t,y,a,g_ in SE: seas[i].add(y)
idea('count','Number of Premier League seasons played in',{i:len(v) for i,v in seas.items()})
z=q[q.c.isin(['PL','LL','SA','BL','FR'])];idea('count','Number of seasons played in Europe’s big five leagues',z.groupby('player_id').ys.nunique())
idea('count','Number of Champions League seasons played in',q[q.c=='CL'].groupby('player_id').ys.nunique(),250)
ps=collections.defaultdict(lambda:collections.Counter())
for i,t,y,a,g_ in SE: ps[i][y]+=g_
idea('count','Most Premier League goals in one season',{i:max(v.values()) for i,v in ps.items()})

# ---- clubs taken together, from career totals so that everyone counts
SETS={'London clubs':'Arsenal FC,Chelsea FC,Tottenham Hotspur,West Ham United,Fulham FC,Crystal Palace,Charlton Athletic,Queens Park Rangers,Wimbledon FC,Brentford FC','clubs from Yorkshire':'Leeds United,Sheffield United,Sheffield Wednesday,Bradford City,Barnsley FC,Hull City,Huddersfield Town,Middlesbrough FC','North East clubs':'Newcastle United,Sunderland AFC,Middlesbrough FC','Midlands clubs':'Aston Villa,Birmingham City,West Bromwich Albion,Wolverhampton Wanderers,Leicester City,Nottingham Forest,Derby County,Coventry City,Stoke City','clubs called City':None,'clubs called United':None,'clubs on the south coast':'Southampton FC,Portsmouth FC,Brighton & Hove Albion,AFC Bournemouth','the big six':'Arsenal FC,Chelsea FC,Tottenham Hotspur,Liverpool FC,Manchester United,Manchester City','clubs outside the big six':None,'clubs that have won the Premier League':','.join(sorted(set(PLW))),
'Arsenal or Tottenham':'Arsenal FC,Tottenham Hotspur','Liverpool or Everton':'Liverpool FC,Everton FC','either Manchester club':'Manchester United,Manchester City','Liverpool or Manchester United':'Liverpool FC,Manchester United','Newcastle or Sunderland':'Newcastle United,Sunderland AFC','Aston Villa or Birmingham':'Aston Villa,Birmingham City','Chelsea or Fulham':'Chelsea FC,Fulham FC','West Ham or Millwall':'','Leeds or Sheffield Wednesday':'Leeds United,Sheffield Wednesday','Ipswich or Norwich':'Ipswich Town,Norwich City','Southampton or Portsmouth':'Southampton FC,Portsmouth FC','Crystal Palace or Brighton':'Crystal Palace,Brighton & Hove Albion','Blackburn or Burnley':'Blackburn Rovers,Burnley FC','clubs that play in claret':'Aston Villa,West Ham United,Burnley FC,Bradford City','clubs that play in stripes':'Newcastle United,Sunderland AFC,Southampton FC,Stoke City,Brighton & Hove Albion,Sheffield United,Sheffield Wednesday,West Bromwich Albion,Brentford FC'}
del SETS['West Ham or Millwall']
PLC={tn[t] for t in INPL};six=set(SETS['the big six'].split(','))
for n,v in SETS.items():
    cs={k for k in PLC if k.endswith(' City')} if n.endswith('City') and v is None else {k for k in PLC if k.endswith(' United')} if n.endswith('United') and v is None else PLC-six if v is None else set(v.split(','))
    assert cs<=PLC,(n,cs-PLC)
    for col,w in ((2,'appearances'),(3,'goals')):
        d={i:sum(r[col] for r in v_['rows'] if r[0]=='PL' and r[1] in cs and r[col]>0) for i,v_ in P.items()}
        idea('rivals' if ' or ' in n or 'either' in n else 'where',f'Premier League {w} for {n}',d,200)

# ---- cups and other leagues. Kept to 2010 onwards or to known players, where the records are good
pp=p[(p.nb_on_pitch>0)&p.player_id.isin(list(P))].copy();yr_=pp.season_name.astype(str);pp['y']=[int(s[:2])+(1900 if int(s[:2])>40 else 2000) if '/' in s else int(s) for s in yr_]
pp=pp[pp.season_name!='25/26']
for ids,n in (({'FAC'},'FA Cup'),({'CGB'},'League Cup'),({'CDR'},'Copa del Rey'),({'DFB'},'German Cup')):
    z=pp[pp.competition_id.isin(ids)&(pp.y>=2010)].groupby('player_id');idea('cup',n+' appearances since 2010',z.nb_on_pitch.sum());idea('cup',n+' goals since 2010',z.goals.sum(),200)
z=pp[pp.competition_id.isin({'FAC','CGB'})&(pp.y>=2010)].groupby('player_id');idea('cup','FA Cup and League Cup goals since 2010',z.goals.sum(),200)
plset={i for i in P if hasPL(i)}
for ids,n in (({'MLS1'},'MLS'),({'TR1'},'Turkish Süper Lig'),({'SA1','SPL'},'Saudi Pro League'),({'BRA1'},'Brazilian Série A'),({'CSL'},'Chinese Super League'),({'AUS1'},'Australian A-League'),({'NL1'},'Dutch Eredivisie')):
    z=pp[pp.competition_id.isin(ids)&pp.player_id.isin(plset)].groupby('player_id')
    idea('abroad',n+' appearances by players who also played in the Premier League',z.nb_on_pitch.sum());idea('abroad',n+' goals by players who also played in the Premier League',z.goals.sum(),200)
for t,n in (('Liverpool FC','Liverpool'),('Manchester United','Manchester United'),('Manchester City','Manchester City'),('Arsenal FC','Arsenal'),('Chelsea FC','Chelsea'),('Tottenham Hotspur','Tottenham'),('Everton FC','Everton'),('Newcastle United','Newcastle'),('Aston Villa','Aston Villa'),('West Ham United','West Ham'),('Leicester City','Leicester'),('FC Barcelona','Barcelona'),('Real Madrid','Real Madrid'),('Bayern Munich','Bayern Munich'),('Paris Saint-Germain','PSG'),('Juventus FC','Juventus'),('AC Milan','AC Milan'),('Inter Milan','Inter Milan'),('Celtic FC','Celtic'),('Borussia Dortmund','Dortmund')):
    z=pp[(pp.team_id==tid[t])&(pp.y>=2010)].groupby('player_id');idea('club10',f'Goals for {n} in all competitions since 2010',z.goals.sum(),200)
z=q[q.c=='PL'].groupby('player_id');idea('odd','Times taken off in the Premier League',z.subed_out.sum())

# ---- countries
sd=SCORED.copy();sd['y']=sd.date.str[:4].astype(int);lost_=collections.Counter()
def scorers(kind,title,z,low=200):
    d=collections.Counter();miss_=[]
    for (nm,te),k in z.groupby(['scorer','team']).size().sort_values(ascending=False).items():
        i=find(nm,te)
        if i is None:
            if len(d)<60: miss_.append((nm,int(k)))
        else: d[i]+=int(k)
    if len(miss_)>12: print('skipped, players missing:',title,miss_[:6]);return
    idea(kind,title,d,low)
for t,n,y in (('UEFA Euro qualification','Euros qualifying goals since 1990',1990),('UEFA Nations League','Nations League goals',2018)):
    scorers('nations',n,sd[(sd.tournament==t)&(sd.y>=y)],80)
comp_=sd[sd.tournament.isin(['FIFA World Cup','UEFA Euro'])]
scorers('nations','World Cup and Euros goals added together since 1990',comp_[comp_.y>=1990],150)

# ---- money. (The injuries table is no use here: it stops at 15 injuries a player.)
mv=pd.read_csv(D+'player_market_value.csv');idea('money','Highest ever market value in € millions',(mv.groupby('player_id').value.max()/1e6+.5).astype(int))
for n in (20,30): 
    mv['y']=mv.date_unix.str[:4].astype(int);z=mv[[i in BD and y-BD[i][0]==n for i,y in zip(mv.player_id,mv.y)]];idea('money',f'Market value in € millions in the year they turned {n}',(z.groupby('player_id').value.max()/1e6+.5).astype(int))
idea('money','All their transfer fees added up, in € millions',(fee.groupby('player_id').m.sum()+.5).astype(int))
sold=pd.read_csv(D+'transfer_history.csv',usecols=['player_id','transfer_date','from_team_id','transfer_type','transfer_fee']);sold['m']=pd.to_numeric(sold.transfer_fee,errors='coerce')/1e6;sold=sold[(sold.m>=1)&(sold.transfer_type=='Transfer')&(sold.transfer_date<'2025-06-01')]
for t,z in sold.groupby('from_team_id'):
    if t in tn and tn[t] in PLC|{'SL Benfica','FC Porto','Ajax Amsterdam','Borussia Dortmund','AS Monaco','Sporting CP','RB Leipzig','Juventus FC','Real Madrid','FC Barcelona'}: 
        d=(z.groupby('player_id').m.max()+.5).astype(int)
        if len(d)>=35 and d.sort_values(ascending=False).head(30).sum()>=450: idea('sold','Transfer fee when '+re.sub(r' (FC|AFC|CP)$|^(AFC|FC|SL|AS) ','',tn[t])+' sold them, in € millions',d)

# ---- groups by name, birthday and so on
word=lambda n:[x for x in f(n).split()];last=lambda n:n.split()[-1]
L_=lambda txt_:set(txt_.split())
SUR={'with a colour for a surname':L_('brown browne white whyte green greene black gray grey rose blanc blanco silver gold scarlett'),
'whose surname is a job':L_('smith taylor baker butcher carter cook cooper turner walker parker potter fisher hunter mason miller milner shearer archer barber bowyer butler carpenter clark clarke fletcher foster gardner harper marshall porter sawyer shepherd skinner tanner thatcher tyler weaver webster wright chandler chapman dyer farmer fowler glover judge knight piper sadler sargent spencer stringer wheeler bishop abbott pope king naylor'),
'whose surname is also a first name':L_('james thomas henry george scott lewis owen alexander martin david jordan barry kelly lee ashley francis arthur anthony adam allan alan allen craig dean duncan elliott howard keith lawrence lloyd murray neville nicholas oliver ray stewart stuart terry tyler vincent wayne michael paul simon stephen samuel morgan gordon graham harry hugo joseph leon marcus mark max neil patrick philip ross russell sidney stanley walter warren carr-dean gary kenny charles'),
'who share a surname with a US president':L_('adams jefferson madison monroe jackson harrison tyler taylor pierce lincoln johnson grant hayes garfield arthur cleveland mckinley roosevelt taft wilson harding coolidge hoover truman kennedy nixon ford carter reagan bush clinton obama trump biden washington'),
'who share a surname with a UK prime minister':L_('attlee baldwin balfour blair brown cameron campbell chamberlain churchill eden george gladstone grey heath johnson law macdonald macmillan major may north peel perceval pitt russell sunak thatcher truss walpole wilson starmer callaghan')}
for n,w in SUR.items(): fun('players '+n,{i for i,v in P.items() if len(word(v['nm']))>1 and f(last(v['nm'])) in w})
sn=lambda v:f(last(v['nm']))
RULE={'whose first name and surname start with the same letter':lambda v:len(word(v['nm']))>1 and word(v['nm'])[0][0]==sn(v)[:1],
'known by one name':lambda v:len(word(v['nm']))==1,
'with a double-barrelled surname':lambda v:'-' in last(v['nm']) and 'Korea' not in v['nat'] and len(v['nm'].split())>1,
'whose surname ends in “son”':lambda v:len(word(v['nm']))>1 and sn(v).endswith('son'),
'whose surname has four letters or fewer':lambda v:len(word(v['nm']))>1 and 0<len(sn(v))<=4 and not {'de','van','der','di','da','el','le','la'}&set(word(v['nm'])[1:-1]),
'whose surname has ten letters or more':lambda v:'-' not in last(v['nm']) and len(sn(v))>=10,
'whose surname starts with Mc or Mac':lambda v:bool(re.match(r'(Mc|Mac)[A-Z]',last(v['nm']))),
'with a Z in their name':lambda v:'z' in f(v['nm']),'with an X in their name':lambda v:'x' in f(v['nm']),
'with “van” or “de” in their name':lambda v:bool({'van','de','der','den'}&set(word(v['nm'])[1:]))}
for n,w in RULE.items(): fun('players '+n,{i for i,v in P.items() if w(v)})
MONTH='January February March April May June July August September October November December'.split()
SIGN=[((1,20),'Capricorns'),((2,19),'Aquarians'),((3,21),'Pisceans'),((4,20),'Ariens'),((5,21),'Taureans'),((6,21),'Geminis'),((7,23),'Cancerians'),((8,23),'Leos'),((9,23),'Virgos'),((10,23),'Librans'),((11,22),'Scorpios'),((12,22),'Sagittarians'),((13,1),'Capricorns')]
for i in P:
    if i in BD: GROUPS['month'].setdefault('players born in '+MONTH[BD[i][1]-1],set()).add(i);GROUPS['sign'].setdefault(next(n for d,n in SIGN if BD[i][1:]<d),set()).add(i)
cs_=lambda v:{r[0] for r in v['rows']}
fun('players who played in all of England’s top four divisions',{i for i,v in P.items() if {'PL','CH','L1','L2'}<=cs_(v)})
NATL={'PL':'E','CH':'E','L1':'E','L2':'E','SP':'S','LL':'ES','SA':'I','BL':'D','FR':'F','NL':'N','PT':'P'}
for n,w in ((3,'three'),(4,'four')): fun(f'players with league games in {w} or more countries',{i for i,v in P.items() if len({NATL[c_] for c_ in cs_(v) if c_ in NATL})>=n})
fun('players who are equally good with both feet',{i for i,b_ in pr[['player_id','foot']].itertuples(index=False) if b_=='both'})
for a_ in 'ABCDFGIJMNPSTUW': GROUPS['land']['players from countries starting with '+a_]={i for i,v in P.items() if v['nat'][:1]==a_}
print(sum(IDEAS.values()),'ideas',dict(IDEAS),{k:len(GROUPS[k]) for k in('fun','month','sign')})
