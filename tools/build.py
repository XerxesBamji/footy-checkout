import pandas as pd,unicodedata,re,json,collections
import pathlib
HERE=pathlib.Path(__file__).parent;D=str(HERE/'raw')+'/';OUT=HERE.parent/'public'/'data'
f=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFKD',str(s).replace('ø','o').replace('Ø','O').replace('ł','l').replace('đ','d').replace('ı','i').replace('ß','ss').replace('ð','d').replace('Ð','D').replace('þ','th').replace('Þ','Th').replace('æ','ae').replace('-',' ')).encode('ascii','ignore').decode().lower()).strip()
p=pd.read_csv(D+'player_performances.csv',low_memory=False);pr=pd.read_csv(D+'player_profiles.csv',low_memory=False)
exec(open(HERE/'recent.py').read()) # last season, this season and the official Premier League records
pr['nm']=pr.player_name.str.replace(r' \(\d+\)$','',regex=True)
bad=pr.player_name.isna()
pr.loc[bad,'nm']=pr.player_slug[bad].astype(str).str.replace('-',' ').str.title()
print('unnamed',bad.sum(),list(pr.nm[bad])[:400:12])
pr['nat']=pr.citizenship.fillna('').str.split('  ').str[0].replace({'Türkiye':'Turkey','Korea, South':'South Korea','Korea, North':'North Korea',"Cote d'Ivoire":'Ivory Coast','Ireland':'Republic of Ireland'})
pr['yr']=pd.to_datetime(pr.date_of_birth,errors='coerce').dt.year.fillna(0).astype(int)
C={'GB1':'PL','GB2':'CH','GB3':'L1','GB4':'L2','SC1':'SP','ES1':'LL','IT1':'SA','L1':'BL','FR1':'FR','NL1':'NL','PO1':'PT','CL':'CL','EL':'EL','UEFA':'EL','UCOL':'EC'}
q=p[p.competition_id.isin(C)&(p.nb_on_pitch>0)].copy();q['c']=q.competition_id.map(C)
q['ys']=q.season_name.str[:2].astype(int).map(lambda y:y+1900 if y>40 else y+2000)
tn=q.sort_values('ys').groupby('team_id').team_name.last().str.replace(r' \(-.*?\)','',regex=True)
g=q.groupby(['player_id','c','team_id'])[['nb_on_pitch','goals','assists']].sum().astype(int).reset_index()
P={}
info=pr.set_index('player_id')[['nm','nat','yr']].to_dict('index')
def pl(i):
    if i not in P: P[i]=dict(info[i],rows=[])
    return P[i]
for r in g.itertuples():
    if r.player_id in info: pl(r.player_id)['rows'].append([r.c,tn[r.team_id],r.nb_on_pitch,r.goals,r.assists])
n=pd.read_csv(D+'player_national_performances.csv').merge(pr[['player_id','citizenship']],on='player_id')
n=n.drop_duplicates(['player_id','team_id'])
n['ct']=n.citizenship.fillna('').str.split('  ').str[0]
b=n.groupby(['ct','team_id']).agg(mx=('matches','max'),k=('matches','size')).reset_index();b=b[(b.mx>=55)&(b.k>12)].sort_values('mx',ascending=False).drop_duplicates('ct')
T=dict(zip(b.team_id,b.ct));NM={'Türkiye':'Turkey','Korea, South':'South Korea',"Cote d'Ivoire":'Ivory Coast','Ireland':'Republic of Ireland'}
print(len(T),'nations; dup teams',len(b)-b.team_id.nunique())
senior=set()
for r in n[n.team_id.isin(T)&(n.matches>0)].sort_values('matches').itertuples(): # most-capped side last, so it decides the country
    m_,g_=int(r.matches),int(r.goals);c_=CAPS.get(r.player_id)
    # newer totals, if they are plainly for the same senior side
    if c_ and (c_[2]==r.team_id or c_[2] is None and m_<=c_[0]<=m_+20 and c_[1]>=g_): m_,g_=max(m_,c_[0]),max(g_,c_[1])
    pl(r.player_id)['nat']=NM.get(T[r.team_id],T[r.team_id]); P[r.player_id]['rows'].append(['IN','',m_,g_,-1]);senior.add(r.player_id)
for i,c_ in CAPS.items(): # missing from the main source, or first capped since
    if i in senior or i not in info or not (c_[2] in T or c_[2] is None and i in SENIOR and info[i]['nat'] in set(NM.get(x,x) for x in T.values())): continue
    v=pl(i)
    if c_[2] in T: v['nat']=NM.get(T[c_[2]],T[c_[2]])
    v['rows'].append(['IN','',c_[0],c_[1],-1])
for v in P.values(): # someone who switched country keeps the side they played most for
    z=[r for r in v['rows'] if r[0]=='IN']
    if len(z)>1: b_=max(z,key=lambda r:r[2]);v['rows']=[r for r in v['rows'] if r[0]!='IN' or r is b_]
# index
idx=collections.defaultdict(list)
for i,v in P.items(): idx[f(v['nm'])].append(i)
new=[0]
AL={'andy cole':'andrew cole','andrew cole':'andy cole','heung min son':'son heung min'}
def find(name,nat=None,comp=None):
    c=idx.get(f(name),[]) or idx.get(AL.get(f(name),''),[])
    if comp: 
        c2=[i for i in c if any(r[0]==comp for r in P[i]['rows'])]
        if c2: c=c2
    if nat: c=[i for i in c if P[i]['nat']==nat]
    return max(c,key=lambda i:sum(max(r[2],0) for r in P[i]['rows'])) if c else None
def add(name,nat,rows,yr=0):
    new[0]-=1;P[new[0]]=dict(nm=name,nat=nat,yr=yr,rows=rows);idx[f(name)].append(new[0]);return new[0]
exec(open(HERE/'extra.py').read())
# every Premier League season, by player and club, and who shares a birthday
INPL=collections.defaultdict(set)
for t,y in q[q.c=='PL'][['team_id','ys']].drop_duplicates().itertuples(index=False): INPL[t].add(y)
hasPL=lambda i:any(r[0]=='PL' for r in P[i]['rows'])
born=collections.defaultdict(list)
for i,t in pr[['player_id','date_of_birth']].dropna().itertuples(index=False): born[str(t)[:10]].append(i)
pl0=pl
def pl(i):
    new_=i not in P;r_=pl0(i)
    if new_: idx[f(r_['nm'])].append(i)
    return r_
exec(open(HERE/'worldcup.py').read())
# tournaments
r=pd.read_csv(D+'res.csv').drop_duplicates(['date','home_team','away_team']);s=pd.read_csv(D+'gs.csv').merge(r[['date','home_team','away_team','tournament']],on=['date','home_team','away_team'])
s=s[s.own_goal.astype(str).str.upper()!='TRUE'];hit=miss=0
for t,c in [('FIFA World Cup','WC'),('UEFA Euro','EU')]:
    for (nm,te),(k,last) in s[s.tournament==t].groupby(['scorer','team']).date.agg(['size','max']).apply(tuple,axis=1).items():
        i=find(nm,te)
        if i is None: # same name under another country label, if they were in a squad for this tournament
            z=[j for j in idx.get(f(nm),[]) if any(j in x for x in (SQUAD if c=='WC' else EURO).values())];i=z[0] if len(z)==1 else None
            z=[j for j in idx.get(f(nm),[]) if P[j]['yr'] and 17<=int(last[:4])-P[j]['yr']<=40 and sum(max(x[2],0) for x in P[j]['rows'])>=80]
            if i is None and len(z)==1: i=z[0]
        if i is None: miss+=1;i=add(nm,te,[])
        else: hit+=1
        P[i]['rows'].append([c,'',-1,int(k),-1])
print('tournament scorers matched',hit,'added',miss)
SCORED=s # groups.py reuses the short names
exec(open(HERE/'groups.py').read())
exec(open(HERE/'ideas.py').read())
clubs=sorted({r[1] for v in P.values() for r in v['rows']});ci={c:i for i,c in enumerate(clubs)}
L=[]
for i,v in P.items():
    if not v['rows']: continue
    a=[v['nm'],v['nat'],v['yr']]
    for c,k,x,y,z in v['rows']: a+=[c,ci[k],x,y,z]
    L.append((-sum(max(r[2],0) for r in v['rows']),a,i))
L.sort(key=lambda t:t[0])
J=lambda a:'[\n'+',\n'.join(json.dumps(x,allow_nan=False,ensure_ascii=False,separators=(',',':')) for x in a)+'\n]\n'
open(OUT/'players.json','w').write(J([x[1] for x in L]));open(OUT/'clubs.json','w').write(J(clubs))
# groups and extra numbers point at positions in players.json
at={x[2]:n for n,x in enumerate(L)};W=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':'))
# each group is sorted and stored as gaps between positions, to keep the file small
gaps=lambda a:[y-x for x,y in zip([0]+a,a)]
rows=lambda d:',\n'.join(W(k)+':'+W(v) for k,v in d.items())
open(OUT/'groups.json','w').write('{\n'+',\n'.join(W(k)+':{\n'+rows({n:gaps(sorted(at[j] for j in x if j in at)) for n,x in v.items()})+'}' for k,v in GROUPS.items())+'\n}\n')
def pairs(v):
    a=sorted((at[j],x) for j,x in v.items() if j in at);return [y for g_,x in zip(gaps([j for j,_ in a]),(x for _,x in a)) for y in (g_,x)]
open(OUT/'stats.json','w').write('{\n'+rows({k:pairs(v) for k,v in TABLES.items()})+'\n}\n')
print(len(L),'players',len(clubs),'clubs');import os;print(os.path.getsize(OUT/'players.json'))
