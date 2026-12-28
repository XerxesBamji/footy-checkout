# Downloads Wikipedia infoboxes for Premier League players into raw/wiki_players.json (name -> infobox wikitext).
# build.py uses them, through missing.py, for players the main source lacks.
import json,re,pathlib,time,urllib.parse,urllib.request,urllib.error
HERE=pathlib.Path(__file__).parent;O=HERE/'raw'/'wiki_players.json'
def api(**k):
    d=urllib.parse.urlencode({'format':'json','formatversion':2,'maxlag':5,**k}).encode()
    for n in range(6):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php',d,{'User-Agent':'quiz-data-script/1.0'}),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get('Retry-After') or 10)+1)
    raise SystemExit('Wikipedia keeps rate-limiting; run again later to carry on')
T=[];c={}
while 1:
    r=api(action='query',list='categorymembers',cmtitle='Category:Premier League players',cmlimit=500,cmnamespace=0,**c);T+=[x['title'] for x in r['query']['categorymembers']]
    if 'continue' not in r: break
    c=r['continue'];time.sleep(1)
got=json.loads(O.read_text()) if O.exists() else {}
todo=[t for t in T if t not in got];print(len(T),'players in the category,',len(todo),'to fetch',flush=True)
def box(t):
    i=re.search(r'\{\{\s*Infobox football',t,re.I)
    if not i: return ''
    n=0
    for m in re.finditer(r'\{\{|\}\}',t[i.start():]):
        n+=1 if m[0]=='{{' else -1
        if n==0: return t[i.start():i.start()+m.end()]
    return ''
for j in range(0,len(todo),50):
    r=api(action='query',prop='revisions',rvprop='content',rvslots='main',rvsection=0,titles='|'.join(todo[j:j+50]))
    for x in r['query']['pages']: got[x['title']]=box(x['revisions'][0]['slots']['main']['content']) if x.get('revisions') else ''
    O.write_text(json.dumps(got,ensure_ascii=False));time.sleep(1)
print('have',len(got),'empty',sum(not v for v in got.values()))
