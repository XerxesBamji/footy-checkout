# Runs first in build.py. The main source stops in autumn 2025, so this
#  1. adds 2025/26 (and any season a player is missing) for the big leagues and cups, from the tm_ files
#  2. swaps every Premier League number for the league's own record, 1992/93 to today (see official.py)
# Players in both sources share an id. Premier League players in neither get 80,000,000 + their official id.
import difflib
T_=lambda n,**k:pd.read_csv(D+f'tm_{n}.csv.gz',low_memory=False,**k)
TMC={'GB1':'Premier League','ES1':'LaLiga','IT1':'Serie A','L1':'Bundesliga','FR1':'Ligue 1','NL1':'Eredivisie','PO1':'Liga Portugal','SC1':'Scottish Premiership','CL':'Champions League','EL':'Europa League','FAC':'FA Cup','CGB':'EFL Cup','CDR':'Copa del Rey','CIT':'Coppa Italia','DFB':'DFB-Pokal','TR1':'Süper Lig','BE1':'Jupiler Pro League','GR1':'Super League 1','DK1':'Superliga'}
gm=T_('games');ev=T_('game_events',usecols=['game_id','type','player_id','description','player_in_id'])
pt_=T_('players');SEASON=lambda y:f'{y%100:02d}/{(y+1)%100:02d}'
a_=T_('appearances',usecols=['game_id','player_id','player_club_id','competition_id','yellow_cards','red_cards','goals','assists'])
a_=a_[a_.competition_id.isin(TMC)].merge(gm[['game_id','season','home_club_id','away_club_id','home_club_goals','away_club_goals']],on='game_id')
p=p[p.season_name!='25/26'];have=set(zip(p.player_id,p.season_name,p.competition_id));anyrow=set(p.player_id)
a_['season_name']=a_.season.map(SEASON)
a_=a_[[k not in have for k in zip(a_.player_id,a_.season_name,a_.competition_id)]]
# someone the main source lacks altogether is only added if these files, which start in 2012, hold a whole career
yb=dict(zip(pt_.player_id,pd.to_datetime(pt_.date_of_birth,errors='coerce').dt.year))
a_=a_[[i in anyrow or yb.get(i,0)>=1993 or c=='GB1' for i,c in zip(a_.player_id,a_.competition_id)]]
lu=T_('game_lineups',usecols=['game_id','player_id','type','position']);lu=lu[lu.game_id.isin(a_.game_id)]
st={(g,i):z for g,i,t,z in lu[['game_id','player_id','type','position']].itertuples(index=False) if t=='starting_lineup'};lined={g for g,_ in st}
off=set(zip(*ev[ev.type=='Substitutions'][['game_id','player_id']].values.T))
pen=ev[(ev.type=='Goals')&ev.description.fillna('').str.contains('Penalty')].groupby(['game_id','player_id']).size().to_dict()
K_=list(zip(a_.game_id,a_.player_id));a_['nb_on_pitch']=1
a_['subed_in']=[int(k[0] in lined and k not in st) for k in K_];a_['subed_out']=[int(k in off) for k in K_];a_['penalty_goals']=[pen.get(k,0) for k in K_]
a_['clean_sheets']=[int(st.get(k)=='Goalkeeper' and (y if c==h else x)==0) for k,c,h,x,y in zip(K_,a_.player_club_id,a_.home_club_id,a_.home_club_goals,a_.away_club_goals)]
a_=a_.rename(columns={'player_club_id':'team_id','red_cards':'direct_red_cards'})
yr_=p.season_name.str[:2].astype(int).map(lambda y:y+1900 if y>40 else y+2000).where(p.season_name.str.contains('/'),pd.to_numeric(p.season_name,errors='coerce'))
cn=p.assign(o=yr_).sort_values('o');cn={**dict(cn[['team_id','team_name']].itertuples(index=False)),**dict(cn[cn.competition_id.isin(['GB1','GB2','GB3','GB4','SC1','ES1','IT1','L1','FR1','NL1','PO1','CL','EL','UEFA','UCOL'])&(cn.nb_on_pitch>0)][['team_id','team_name']].itertuples(index=False))} # last name used in a league the game covers;cn={**dict(T_('clubs')[['club_id','name']].itertuples(index=False)),**cn}
SUM=['nb_on_pitch','goals','assists','subed_in','subed_out','yellow_cards','direct_red_cards','penalty_goals','clean_sheets']
new_=a_.groupby(['player_id','season_name','competition_id','team_id'])[SUM].sum().reset_index()
new_['team_name']=new_.team_id.map(cn);new_['competition_name']=new_.competition_id.map(TMC)
# the match files stop before the 2026 Champions League final: name, club, and s for a scorer, p for a penalty, i on, o off
FINAL={583:'Matvey Safonov,Achraf Hakimi,Marquinhos:o,Willian Pacho,Nuno Mendes,João Neves,Vitinha:o,Fabián Ruiz:o,Désiré Doué,Ousmane Dembélé:op,Khvicha Kvaratskhelia:o,Lucas Beraldo:i,Ilya Zabarnyi:i,Warren Zaïre-Emery:i,Gonçalo Ramos:i,Bradley Barcola:i',
11:'David Raya,Cristhian Mosquera:o,William Saliba,Gabriel,Piero Hincapié,Declan Rice,Myles Lewis-Skelly:o,Bukayo Saka:o,Martin Ødegaard:o,Leandro Trossard:o,Kai Havertz:os,Jurriën Timber:i,Eberechi Eze:i,Noni Madueke:i,Martín Zubimendi:i,Gabriel Martinelli:i,Viktor Gyökeres:i'}
nm_=dict(zip(pt_.player_id,pt_.name.map(f)));cl_=(new_.season_name=='25/26')&(new_.competition_id=='CL')
if gm[(gm.season==2025)&(gm.competition_id=='CL')].date.max()<'2026-05-30':
    for t,l in FINAL.items():
        for e in l.split(','):
            e,_,w=e.partition(':');k=new_.index[cl_&(new_.team_id==t)&(new_.player_id.map(nm_)==f(e))]
            if len(k)!=1: print('final: not found',e,len(k));continue
            for c,n_ in (('nb_on_pitch',1),('goals',int('s' in w or 'p' in w)),('penalty_goals',int('p' in w)),('subed_in',int('i' in w)),('subed_out',int('o' in w))): new_.loc[k,c]+=n_
print('season rows added from the match files',len(new_),'players',new_.player_id.nunique(),'without them before',len(set(new_.player_id)-anyrow))
p=pd.concat([p,new_],ignore_index=True)
POSN={'Attack':'Attack','Defender':'Defender','Midfield':'Midfield','Goalkeeper':'Goalkeeper'}
def profiles(rows): 
    global pr
    pr=pd.concat([pr,pd.DataFrame(rows,columns=['player_id','player_slug','player_name','date_of_birth','place_of_birth','country_of_birth','height','citizenship','position','foot'])],ignore_index=True)
need=set(p.player_id)-set(pr.player_id);z=pt_[pt_.player_id.isin(need)]
profiles([(r.player_id,r.player_code,r.name_,str(r.date_of_birth)[:10] if r.date_of_birth==r.date_of_birth else None,str(r.city_of_birth).strip(),r.country_of_birth,r.height_in_cm,r.country_of_citizenship,f'{r.position} - {r.sub_position}',r.foot) for r in z.rename(columns={'name':'name_'}).itertuples()])

# ---- the league's own records
OFF=json.load(open(D+'pl_official.json'));LAST=max(map(int,OFF['seasons']))
ot={};glb=p[p.competition_id=='GB1'];byname={}
for t,n_ in glb.sort_values('season_name')[['team_id','team_name']].itertuples(index=False): byname[re.sub(r' \(-.*?\)','',n_)]=t
tidy_=lambda s:re.sub(r'\b(fc|afc|cf)\b','',f(s.replace('&','and'))).strip()
bt={tidy_(k):t for k,t in byname.items()}
for y,o in OFF['seasons'].items():
    for t,n_ in o['teams'].items():
        k=bt.get(tidy_(n_));ot[t]=k
        if k is None and n_ not in ('Coventry City',): print('club not matched',n_)
MON={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
def dob(s):
    m=re.match(r'(\d+) (\w+) (\d{4})',s or '');return f'{int(m[3])}-{MON[m[2]]:02d}-{int(m[1]):02d}' if m else ''
def same(a,b):
    # a shared birthday only counts as the same person if a surname agrees too, or the names are nearly the same
    a,b=f(a),f(b);x,y=a.split(),b.split()
    return bool(x and y) and (x[-1] in y or y[-1] in x or len(x)>1<len(y) and difflib.SequenceMatcher(None,a,b).ratio()>.8)
near=lambda a,b:difflib.SequenceMatcher(None,f(a),f(b)).ratio()
pn=dict(zip(pr.player_id,pr.player_name.fillna(pr.player_slug.astype(str).str.replace('-',' ')).str.replace(r' \(\d+\)$','',regex=True)))
pb={i:str(d)[:10] for i,d in zip(pr.player_id,pr.date_of_birth)};born=collections.defaultdict(list);byn=collections.defaultdict(list)
for i,d in pb.items(): born[d].append(i);byn[f(pn[i])].append(i)
rec=collections.defaultdict(set);who=collections.defaultdict(set) # season, club -> who the other source has there
for i,s_,t in glb[glb.nb_on_pitch>0][['player_id','season_name','team_id']].itertuples(index=False): rec[i].add((s_,t));who[s_,t].add(i)
spell=collections.defaultdict(dict)
for y,o in OFF['seasons'].items():
    for k,v in o['club'].items():
        i,t=k.split('|')
        if v.get('appearances'): spell[i][int(y),ot[t]]=v
OID={};how=collections.Counter();fresh_=[]
for o,v in OFF['players'].items():
    if o not in spell: continue
    mine_={(SEASON(y),t) for y,t in spell[o]};d=dob(v['born']);nm=v['name']
    score=lambda i:(len(mine_&rec[i]),near(pn[i],nm))
    c=[i for i in born.get(d,[]) if same(pn[i],nm) or len(mine_&rec[i])>=max(1,len(rec[i])*.8) and near(pn[i],nm)>.3 or mine_==rec[i]];h_='birthday'
    if not c: # a wrong birthday in one source: the name and at least one club and season must agree
        c=[i for i in {i for k in mine_ for i in who[k]} if (f(pn[i])==f(nm) or near(pn[i],nm)>.85 or same(pn[i],nm) and abs(int(pb[i][:4] if pb[i][:4].isdigit() else 0)-int(d[:4] or 0))<=1 and len(mine_&rec[i])==len(mine_|rec[i])) ];h_='club and name'
    if not c and d: c=[i for i in byn.get(f(nm),[]) if pb[i][:4]==d[:4]];h_='name and year'
    if c: OID[o]=max(c,key=score)
    else: OID[o]=80_000_000+int(o);h_='new';fresh_.append(o)
    how[h_]+=1
dup=[k for k,n_ in collections.Counter(OID.values()).items() if n_>1]
for i in dup: # two official players landed on one: the closer name keeps it
    os_=sorted((o for o in OID if OID[o]==i),key=lambda o:-near(pn[i],OFF['players'][o]['name']))
    twin=len({OFF['players'][o]['born'] for o in os_})==1 and not {k for k in spell[os_[0]]}&{k for k in spell[os_[1]]} and same(OFF['players'][os_[0]]['name'],OFF['players'][os_[1]]['name'])
    print('two official players, one id:',pn[i],[OFF['players'][o]['name'] for o in os_],'kept as one' if twin else 'split')
    if not twin:
        for o in os_[1:]: OID[o]=80_000_000+int(o);fresh_.append(o)
print('official players matched',dict(how))
PI=lambda v:next((b for a,b in (('Goalkeeper','Goalkeeper'),('Left Full','Left-Back'),('Right Full','Right-Back'),('Left Wing','Left Winger'),('Right Wing','Right Winger'),('Winger','Left Winger'),('Central Defender','Centre-Back'),('Defensive','Defensive Midfield'),('Attacking Midfield','Attacking Midfield'),('Striker','Centre-Forward')) if a in v['info']),{'G':'Goalkeeper','D':'Defender','M':'Midfield','F':'Attack'}.get(v['pos'],''))
# names.json: the names people know, where the league's differ (Matt, not Matthew, Le Tissier)
LAND={'Cote D’Ivoire':'Ivory Coast','Trinidad & Tobago':'Trinidad and Tobago','Bosnia & Herzegovina':'Bosnia-Herzegovina','Turkiye':'Turkey','Ireland':'Republic of Ireland'}
FAM=json.load(open(HERE/'names.json'))
profiles([(80_000_000+int(o),'',FAM.get(o,v['name']),dob(v['born']) or None,v['place'],v['from'],0,LAND.get(v['nat'],v['nat']),PI(v),'') for o in fresh_ for v in [OFF['players'][o]]])
old_={(i,s_):r for i,s_,*r in glb.groupby(['player_id','season_name'])[['subed_in','subed_out','penalty_goals','clean_sheets','direct_red_cards']].sum().reset_index().itertuples(index=False)}
rows_=[]
for o,sp in spell.items():
    i=OID[o];done=set();gk=OFF['players'][o]['pos']=='G'
    for (y,t),v in sorted(sp.items(),key=lambda e:(e[0][0],-e[1]['appearances'])):
        A_=OFF['seasons'][str(y)]['all'];x=lambda s:A_.get(s,{}).get(o,0) if y not in done else 0
        was=old_.get((i,SEASON(y))) if y not in done else None # Opta did not log these before 2006, so the bigger number wins
        q_=lambda s,j:max(x(s),int(was[j]) if was and was[j]==was[j] else 0)
        rows_.append((i,SEASON(y),'GB1','Premier League',t,cn.get(t),v['appearances'],v.get('goals',0),v.get('goal_assist',0),q_('total_sub_on',0),q_('total_sub_off',1),x('yellow_card'),q_('red_card',4),q_('att_pen_goal',2),q_('clean_sheet',3) if gk else 0));done.add(y)
offp=pd.DataFrame(rows_,columns=['player_id','season_name','competition_id','competition_name','team_id','team_name']+['nb_on_pitch','goals','assists','subed_in','subed_out','yellow_cards','direct_red_cards','penalty_goals','clean_sheets'])
OLDPL=glb.groupby('player_id').nb_on_pitch.sum().to_dict()
lost_=[(int(n_),pn[i]) for i,n_ in OLDPL.items() if n_>0 and i not in set(offp.player_id)]
print('in the old source but not the official one',len(lost_),sorted(lost_,reverse=True)[:12])
p=pd.concat([p[p.competition_id!='GB1'],offp],ignore_index=True)

# ---- transfers, market values and caps since the main source stopped
pr['player_name']=[FAM.get(k,n_) for k,n_ in zip(pr.player_id.map({i:o for o,i in OID.items()}),pr.player_name)]
h_=pd.read_csv(D+'transfer_history.csv',low_memory=False);tt=T_('transfers');tt=tt[(tt.transfer_date>='2025-06-01')&(tt.transfer_date<='2026-07-06')]
TRANSFERS=pd.concat([h_[h_.transfer_date<'2025-06-01'],tt.rename(columns={'from_club_id':'from_team_id','to_club_id':'to_team_id'}).assign(transfer_type='Transfer')[['player_id','transfer_date','from_team_id','to_team_id','transfer_type','transfer_fee']]],ignore_index=True)
vv=T_('player_valuations').rename(columns={'date':'date_unix','market_value_in_eur':'value'})[['player_id','date_unix','value']]
VALUES=pd.concat([pd.read_csv(D+'player_market_value.csv'),vv],ignore_index=True)
nt_=set(T_('national_teams').national_team_id)
CAPS={r.player_id:(int(r.international_caps),int(r.international_goals) if r.international_goals==r.international_goals else 0,r.current_national_team_id if r.current_national_team_id in nt_ else None) for r in pt_[(pt_.last_season==2025)&(pt_.international_caps>0)].itertuples()}
# those caps may be for a youth side, unless the player has been to a tournament or scored for the senior team
fin=T_('appearances',usecols=['player_id','competition_id']);SENIOR=set(fin[fin.competition_id.isin(['FIWC','AFCN','EURO','COPA','GC'])].player_id)
sc=pd.read_csv(D+'gs.csv',usecols=['date','team','scorer']);sc=sc[sc.date>='2015'];sc=set(zip(sc.scorer.map(f),sc.team))
SENIOR|={i for i,n_,k,c_ in pt_[['player_id','name','international_goals','country_of_citizenship']].itertuples(index=False) if k>0 and (f(n_),{'Türkiye':'Turkey','Korea, South':'South Korea',"Cote d'Ivoire":'Ivory Coast','Ireland':'Republic of Ireland'}.get(c_,c_)) in sc}
