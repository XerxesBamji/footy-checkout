# Premier League players the main source lacks, from Wikipedia infoboxes (see wiki_players.py). Run by build.py.
# An infobox gives league games per spell, so a spell is used only when the club was in the Premier League
# throughout it. A player with a spell that was partly in another division is left out, not guessed.
BOX=json.load(open(HERE/'raw'/'wiki_players.json'))
ck=lambda s:re.sub(r'\b(fc|afc|cf|football club)\b','',f(re.sub(r'[.]','',s).replace('&','and'))).strip()
pls=p[(p.competition_id=='GB1')&(p.season_name!='25/26')][['team_id','season_name']].drop_duplicates()
INPL=collections.defaultdict(set)
for t,s in pls.itertuples(index=False): y=int(s[:2]);INPL[t].add(y+(1900 if y>40 else 2000))
CK={ck(tn[t].replace('&','and')):t for t in INPL}
def read(t):
    g=dict((a.strip(),b.strip()) for a,b in re.findall(r'\n\s*\|\s*([a-z_]+\d*)\s*=[ \t]*([^\n]*)',t))
    d=re.search(r'\{\{\s*birth[ _-]date[^}]*\}\}',t,re.I);d=[int(x) for x in re.findall(r'(?<=\|)\s*(\d+)\s*(?=[|}])',d[0])][:3] if d else []
    out=[];bad=0;n=1
    while f'clubs{n}' in g or f'years{n}' in g:
        cl=g.get(f'clubs{n}','');m=re.search(r'\[\[([^|\]]*)',cl);k=CK.get(ck(m[1] if m else cl))
        ys=[int(x) for x in re.findall(r'\d{4}',re.sub(r'<ref.*','',g.get(f'years{n}','')))];n_=lambda q:(re.match(r"\D{0,3}(\d+)",re.sub(r'<ref.*|\{\{.*','',g.get(q,''))) or [0,None])[1]
        a,b=n_(f'caps{n}'),n_(f'goals{n}');n+=1
        if k is None: continue
        if not ys: bad+=1;continue
        lo=ys[0];hi=ys[1] if len(ys)>1 else (lo if '–' not in g.get(f'years{n-1}','') and '-' not in g.get(f'years{n-1}','') else 2027)
        seas=set(range(lo,hi)) or {lo,lo-1}
        near=INPL[k]&(seas|{lo-1,hi})
        if not near or hi<1993: continue
        if a is None or hi>=2026: bad+=1;continue
        if int(a)==0: continue
        if (not seas<=INPL[k]) if len(seas)>1 and lo!=hi else not seas<=INPL[k]: bad+=1;continue
        out.append((k,int(a),int(b or 0),lo,hi,'loan' in cl.lower() or '→' in cl))
    nat=re.search(r'national_team\d+\s*=\s*\[\[[^\]|]*\|?([^\]]*)',t)
    return d,out,bad
WIKI={k:read(v) for k,v in BOX.items() if v}

born=collections.defaultdict(list)
for i,t in pr[['player_id','date_of_birth']].dropna().itertuples(index=False): born[str(t)[:10]].append(i)
pl0=pl
def pl(i):
    new_=i not in P;r_=pl0(i)
    if new_: idx[f(r_['nm'])].append(i)
    return r_
hasPL=lambda i:any(r[0]=='PL' for r in P[i]['rows'])
WSTAY=[];WFACT={};WHAND={};left=[]
def country(t):
    for m in reversed(re.findall(r'national_team\d+\s*=\s*([^\n]*)',t)):
        m=re.sub(r'.*\[\[(?:[^|\]]*\|)?([^\]]*)\]\].*',r'\1',m).strip()
        if m and not re.search(r'U-?\d|under| B$|Olympic|XI|Schoolboys|futsal|beach',m,re.I): return NM.get(m,m)
    m=re.search(r'birth_place\s*=\s*([^\n]*)',t);m=re.sub(r'<ref.*|\[\[(?:[^|\]]*\|)?|\]\]','',m[1]).split(',')[-1].strip() if m else ''
    return m if re.fullmatch(r'[A-Z][A-Za-z ]+',m) else ''
for k,(d,o,bad) in WIKI.items():
    nm=re.sub(r' \(.*','',k);w={x for x in f(nm).split() if len(x)>2}
    if len(d)<3 or not (o or bad): continue
    h=[i for i in born.get('%04d-%02d-%02d'%tuple(d),[]) if w&set(f(info[i]['nm']).split())]
    if any(i in P and hasPL(i) for i in h) or any(hasPL(i) and P[i]['yr'] in (0,d[0]) for i in idx.get(f(nm),[])): continue
    if bad: left.append(nm);continue
    i=h[0] if h else next((i for i in idx.get(f(nm),[]) if P[i]['yr'] in (0,d[0])),None)
    if i is None: i=add(nm,country(BOX[k]),[],d[0]);info[i]={'nm':nm};born['%04d-%02d-%02d'%tuple(d)].append(i)
    elif i>0: pl(i)
    if not P[i]['yr']: P[i]['yr']=d[0]
    s_=collections.defaultdict(lambda:[0,0])
    for t,a_,g_,lo,hi,_ in o:
        s_[t][0]+=a_;s_[t][1]+=g_
        WSTAY.append((i,t,(lo,hi)))
    P[i]['rows']+=[['PL',tn[t],a_,g_,-1] for t,(a_,g_) in s_.items()]
    WHAND[nm if nm not in WHAND else k]=i
    if i<0:
        x=BOX[k];z=re.search(r'\n\s*\|\s*position\s*=([^\n]*)',x);z=z[1].lower() if z else ''
        hm=re.search(r'height\s*=\s*\D{0,20}(\d)\.(\d\d)',x);b_=re.search(r'birth_place\s*=\s*\[*([^|\],\n]*)',x)
        pos=next((v for a_,v in (('goalkeeper','Goalkeeper'),('centre back','Centre-Back'),('centre-back','Centre-Back'),('central defender','Centre-Back'),('left back','Left-Back'),('left-back','Left-Back'),('right back','Right-Back'),('right-back','Right-Back'),('winger','Left Winger'),('striker','Centre-Forward'),('forward','Centre-Forward'),('defensive midfielder','Defensive Midfield'),('attacking midfielder','Attacking Midfield')) if a_ in z),'')
        WFACT[i]=(pos,'',float(hm[1]+hm[2]) if hm else 0,b_[1].strip() if b_ else '')
print('added from Wikipedia',len(WHAND),'left out, split between divisions',len(left))
