# Downloads every player's Premier League record, by season and club, from the league's own stats service.
# Finished seasons are kept in raw/pl_official.json, so running it again only refreshes the current one.
import json,time,pathlib,urllib.request as u
from concurrent.futures import ThreadPoolExecutor
OUT=pathlib.Path(__file__).parent/'raw'/'pl_official.json'
def get(x):
    for n in range(5):
        try:
            r=u.Request('https://footballapi.pulselive.com/football/'+x,headers={'Origin':'https://www.premierleague.com','Referer':'https://www.premierleague.com/','User-Agent':'Mozilla/5.0'})
            return json.load(u.urlopen(r,timeout=40))
        except Exception as e:
            if n==4: raise
            time.sleep(2*2**n)
def stat(s,season,team=None):
    d=get(f'stats/ranked/players/{s}?page=0&pageSize=1000&compSeasons={season}&comps=1&altIds=true'+(f'&teams={team}' if team else ''))['stats']
    assert d['pageInfo']['numPages']<=1,(s,season,team)
    return d['content']
D=json.loads(OUT.read_text()) if OUT.exists() else {'players':{},'seasons':{}}
S=get('competitions/1/compseasons?page=0&pageSize=50')['content']
year=lambda s:int(next(w for w in s['label'].replace('/',' ').split() if w.isdigit() and len(w)==4))
S=sorted((year(s),int(s['id'])) for s in S);now=S[-1][0]
for y,id_ in S:
    if str(y) in D['seasons'] and y<now-1: continue
    T=[(int(t['id']),t['name']) for t in get(f'teams?pageSize=100&compSeasons={id_}&comps=1&altIds=true&page=0')['content']]
    jobs=[(s,id_,t) for t,_ in T for s in ('appearances','goals','goal_assist')]+[(s,id_,None) for s in ('yellow_card','red_card','clean_sheet','total_sub_on','total_sub_off','att_pen_goal')]
    with ThreadPoolExecutor(6) as ex: R=list(ex.map(lambda j:stat(*j),jobs))
    o={'teams':dict((str(t),n) for t,n in T),'club':{},'all':{}}
    for (s,_,t),c in zip(jobs,R):
        for e in c:
            w=e['owner'];k=str(int(w['playerId']));b=w.get('birth',{});i=w.get('info',{})
            D['players'][k]={'name':w['name']['display'],'born':b.get('date',{}).get('label',''),'nat':w.get('nationalTeam',{}).get('country') or b.get('country',{}).get('country',''),'place':b.get('place',''),'from':b.get('country',{}).get('country',''),'pos':i.get('position',''),'info':i.get('positionInfo',''),'opta':w.get('altIds',{}).get('opta','')}
            if t: o['club'].setdefault(f'{k}|{t}',{})[s]=int(e['value'])
            else: o['all'].setdefault(s,{})[k]=int(e['value'])
    D['seasons'][str(y)]=o;OUT.write_text(json.dumps(D,ensure_ascii=False))
    print(y,len(T),'clubs',len(o['club']),'player spells',sum(v.get('appearances',0) for v in o['club'].values()),'appearances',flush=True)
print(len(D['players']),'players')
