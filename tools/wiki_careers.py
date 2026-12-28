# Downloads the career tables of the players listed in raw/wiki_todo.json (missing.py writes it) into raw/wiki_careers.json.
import json,re,pathlib,time,urllib.parse,urllib.request,urllib.error
HERE=pathlib.Path(__file__).parent;O=HERE/'raw'/'wiki_careers.json'
def api(**k):
    d=urllib.parse.urlencode({'format':'json','formatversion':2,'maxlag':5,**k}).encode()
    for n in range(8):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://en.wikipedia.org/w/api.php',d,{'User-Agent':'quiz-data-script/1.0'}),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            time.sleep(int(e.headers.get('Retry-After') or 10)+1)
    raise SystemExit('Wikipedia keeps rate-limiting; run again later to carry on')
todo=json.loads((HERE/'raw'/'wiki_todo.json').read_text());got=json.loads(O.read_text()) if O.exists() else {}
todo=[t for v in todo.values() for t in v if t not in got];print(len(todo),'to fetch',flush=True)
for j in range(0,len(todo),25):
    c={}
    while 1:
        r=api(action='query',prop='revisions',rvprop='content',rvslots='main',titles='|'.join(todo[j:j+25]),**c)
        for x in r['query']['pages']:
            if x.get('revisions'): got[x['title']]=[m for m in re.findall(r'\{\|.*?\n\|\}',x['revisions'][0]['slots']['main']['content'],re.S) if 'eason' in m]
        if 'continue' not in r: break
        c=r['continue'];time.sleep(.7)
    O.write_text(json.dumps(got,ensure_ascii=False));time.sleep(.7)
print('have',len(got),'without a table',sum(not v for v in got.values()))
