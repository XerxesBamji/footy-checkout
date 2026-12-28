# World Cup squads and appearances, run by build.py. Appearances are only recorded from 1970.
wp=pd.read_csv(D+'wc_players.csv',keep_default_na=False);wp=wp[wp.female==0]
sq=pd.read_csv(D+'wc_squads.csv',keep_default_na=False);sq=sq[sq.tournament_name.str.contains("Men's")&sq.player_id.isin(wp.player_id)]
ap=pd.read_csv(D+'wc_apps.csv',keep_default_na=False);ap=ap[ap.tournament_name.str.contains("Men's")]
napp=ap.groupby('player_id').match_id.nunique().to_dict()
team_={'West Germany':'Germany','East Germany':'German DR','Soviet Union':'Russia','Republic of Ireland':'Republic of Ireland'}
nation=sq.sort_values('tournament_id').groupby('player_id').team_name.last().replace(team_).to_dict()
born=collections.defaultdict(list)
for i,t in pr[['player_id','date_of_birth']].dropna().itertuples(index=False): born[str(t)[:10]].append(i)
WCP={};fresh=0
for r_ in wp.itertuples():
    if r_.player_id not in nation: continue
    nm=' '.join(x for x in (r_.given_name,r_.family_name) if x!='not applicable');w={x for x in f(nm).split() if len(x)>2}
    h=[i for i in born.get(r_.birth_date,[]) if w&set(f(info[i]['nm']).split())]
    i=max(h,key=lambda i:len(w&set(f(info[i]['nm']).split()))) if h else find(nm,nation[r_.player_id])
    if i is None:
        if napp.get(r_.player_id,0)<1: continue
        y=r_.birth_date[:4];i=add(nm,nation[r_.player_id],[],int(y) if y.isdigit() else 0);fresh+=1
    if i>0: pl(i)
    WCP[r_.player_id]=i
    if napp.get(r_.player_id): P[i]['rows'].append(['WC','',int(napp[r_.player_id]),-1,-1])
print('World Cup players matched',len(WCP)-fresh,'added',fresh)
SQUAD=collections.defaultdict(set)
for t,n_,i in sq[['tournament_id','team_name','player_id']].itertuples(index=False):
    if i in WCP: SQUAD[int(t[3:]),n_].add(WCP[i])
WCWIN={1970:'Brazil',1974:'West Germany',1978:'Argentina',1982:'Italy',1986:'Argentina',1990:'West Germany',1994:'Brazil',1998:'France',2002:'Brazil',2006:'Italy',2010:'Spain',2014:'Germany',2018:'France',2022:'Argentina'}
