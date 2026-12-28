# Reads award winners and Euro squads from Wikipedia into awards.json, which build.py uses.
# Only needed to refresh those lists. Delete raw/wiki first to download the pages again.
import json,re,pathlib,time,urllib.parse,urllib.request
HERE=pathlib.Path(__file__).parent;W=HERE/'raw'/'wiki';W.mkdir(parents=True,exist_ok=True)
def page(t):
    p=W/(t+'.txt')
    if not p.exists():
        u='https://en.wikipedia.org/w/index.php?action=raw&title='+urllib.parse.quote(t)
        p.write_text(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'quiz-data-script/1.0'}),timeout=30).read().decode());time.sleep(5)
    return p.read_text()
def name(l):
    m=re.search(r'\{\{\s*sort ?name\s*\|([^|}]*)\|([^|}]*)',l,re.I)
    if m: return ' '.join(x.strip() for x in m.groups() if x.strip())
    m=re.search(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',l)
    return m and re.sub(r'\s*\(.*\)$','',m[1]).strip()
def part(t,a,b): return t[t.index(a):t.index(b,t.index(a))]
A={}
names=lambda s:[name(l) for l in s.split('\n') if re.search(r'sort ?name',l,re.I)]
hold=[]
for y in (1990,2000,2010,2020):
    season=''
    for x in re.split(r'\n(?====)',page(f'PFA_Team_of_the_Year_({y}s)')):
        h=x.split('\n')[0]
        if re.match(r'===[^=]',h): season=re.sub('=','',h).strip()
        elif re.match(r'====\s*(FA )?Premier League',h):
            r=[name(l) for l in x.split('\n') if re.match(r'!\s*scope="?row',l)];hold+=r
            if len(r)!=11: print(season,len(r))
A['PFA Team of the Year']=hold
A['Premier League Player of the Month']=names(part(page('Premier_League_Player_of_the_Month'),'==List of winners==','==Multiple winners=='))
A['Premier League Goal of the Month']=names(part(page('Premier_League_Goal_of_the_Month'),'== Winners ==','==Multiple winners=='))
A['hat-trick']=names(part(page('List_of_Premier_League_hat-tricks'),'==Hat-tricks==','==Multiple hat-tricks=='))
A={k:sorted({n for n in v if n}) for k,v in A.items()}
E={}
for y in range(1996,2025,4):
    team=''
    for l in page(f'UEFA_Euro_{y}_squads').split('\n'):
        h=re.match(r'===\s*([^=]+?)\s*===',l)
        if h: team=re.sub(r'\{\{.*?\}\}','',h[1]).strip()
        m=re.search(r'nat fs.*?player',l)
        if m:
            b=re.search(r'birth date and age2?[^}]*\}\}',l,re.I);d=[int(x) for x in re.findall(r'\|\s*0*(\d+)',b[0])] if b else []
            n=name(l[l.index('name='):]) if 'name=' in l else None
            if n is None or len(d)<3: print('skipped',y,l[:120]);continue
            E.setdefault(f'{y}|{team}',[]).append([n,'%04d-%02d-%02d'%tuple(d[-3:])])
json.dump({'awards':A,'euros':E},open(HERE/'awards.json','w'),ensure_ascii=False,indent=0)
print({k:len(v) for k,v in A.items()},len(E),'squads',sorted({len(v) for v in E.values()}))
