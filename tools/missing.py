# Premier League players the main source lacks, from Wikipedia infoboxes (see wiki_players.py). Run by build.py.
# An infobox gives league games per spell, so a spell is used only when the club was in the Premier League
# throughout it. Season-by-season career tables (wiki_careers.py) come first where a player has one.
# A player with neither a full table nor clear spells is left out, not guessed.
import difflib
BOX=json.load(open(HERE/'raw'/'wiki_players.json'))
ck=lambda s:re.sub(r'\b(fc|afc|cf|football club)\b','',f(re.sub(r'[.]','',s).replace('&','and'))).strip()
pls=p[(p.competition_id=='GB1')&(p.season_name!='25/26')][['team_id','season_name']].drop_duplicates()
INPL=collections.defaultdict(set)
for t,s in pls.itertuples(index=False): y=int(s[:2]);INPL[t].add(y+(1900 if y>40 else 2000))
CK={ck(tn[t].replace('&','and')):t for t in INPL}
FIELD={}
def read(id_,t):
    # fields are split on | outside any link or template, as some infoboxes put several on one line
    t=re.sub(r'<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>','',t,flags=re.S);n=0;z=[''];
    for x in re.split(r'(\[\[|\]\]|\{\{|\}\}|\|)',t[2:]):
        if x in ('[[','{{'): n+=1
        elif x in (']]','}}'): n-=1
        if x=='|' and n<=0: z.append('')
        else: z[-1]+=x
    g={a.strip():b.strip() for a,b in (x.split('=',1) for x in z if '=' in x)}
    bd=g.get('birth_date','')+' '+g.get('dateofbirth','');MON='January February March April May June July August September October November December'.split()
    for i,m in enumerate(MON): bd=re.sub(m,str(i+1),bd)
    d=re.search(r'\{\{\s*birth[ _-]date[^}]*\}\}',bd,re.I);d=[int(x) for x in re.findall(r'(?<=\|)\s*(\d+)\s*(?=[|}])',d[0])][:3] if d else []
    if not d:
        m=re.match(r'\s*(\d{1,2}) (\d{1,2}),? (\d{4})',bd);d=[int(m[3]),int(m[2]),int(m[1])] if m else []
    out=[];bad=set();n=1
    while f'clubs{n}' in g or f'years{n}' in g:
        cl=g.get(f'clubs{n}','');m=re.search(r'\[\[([^|\]]*)',cl);k=CK.get(ck(m[1] if m else cl))
        ys=[int(x) for x in re.findall(r'\d{4}',re.sub(r'<ref.*','',g.get(f'years{n}','')))];n_=lambda q:(re.match(r"\D{0,3}(\d+)",re.sub(r'<ref.*|\{\{.*','',g.get(q,''))) or [0,None])[1]
        a,b=n_(f'caps{n}'),n_(f'goals{n}');n+=1
        if k is None: continue
        if not ys: bad.add(k);continue
        lo=ys[0];hi=ys[1] if len(ys)>1 else (lo if '–' not in g.get(f'years{n-1}','') and '-' not in g.get(f'years{n-1}','') else 2027)
        seas=set(range(lo,hi)) or {lo,lo-1}
        near=INPL[k]&(seas|{lo-1,hi})
        if not near or hi<1993: continue
        if a is None or hi>=2026: bad.add(k);continue
        if int(a)==0: continue
        if (not seas<=INPL[k]) if len(seas)>1 and lo!=hi else not seas<=INPL[k]: bad.add(k);continue
        out.append((k,int(a),int(b or 0),lo,hi,'loan' in cl.lower() or '→' in cl))
    FIELD[id_]=g
    return d,out,bad
WIKI={k:read(k,v) for k,v in BOX.items() if v}

# a shared birthday only counts as the same person if a surname agrees too, or the names are nearly the same
def same(a,b):
    a,b=f(a),f(b);x,y=a.split(),b.split()
    return bool(x and y) and (x[-1] in y or y[-1] in x or len(x)>1<len(y) and difflib.SequenceMatcher(None,a,b).ratio()>.8)
born=collections.defaultdict(list)
for i,t in pr[['player_id','date_of_birth']].dropna().itertuples(index=False): born[str(t)[:10]].append(i)
pl0=pl
def pl(i):
    new_=i not in P;r_=pl0(i)
    if new_: idx[f(r_['nm'])].append(i)
    return r_
hasPL=lambda i:any(r[0]=='PL' for r in P[i]['rows'])
exec(open(HERE/'careers.py').read())
CAREER=HERE/'raw'/'wiki_careers.json';CAREER=json.loads(CAREER.read_text()) if CAREER.exists() else {}
WSTAY=[];todo=[];tabled=0;WFACT={};WHAND={};WTITLE={};left=[]
LAND={'West Germany':'Germany','Macedonia':'North Macedonia','FR Yugoslavia':'Yugoslavia','Matabeleland':'Zimbabwe','Birmingham England':'England','USA':'United States','Zaire':'DR Congo'}
def country(g):
    # (country, True if it is their senior national team): senior side first, then a B or youth side, then birthplace
    tidy=lambda m:LAND.get((m:=m.split('/')[-1].strip(' }\n')),NM.get(m,m));low=''
    for a in sorted((a for a in g if re.fullmatch(r'national_?team\d*',a)),reverse=True):
        m=re.sub(r'.*?\[\[(?:[^|\]]*\|)?([^\]]*)\]\].*',r'\1',g[a],flags=re.S).strip()
        if not m or re.search(r'Olympic|XI|futsal|beach|Great Britain',m,re.I): continue
        z=re.sub(r"\s+(U-?\d+|under.*|B|C|A2|A'|semi-pro.*|Junior.*|Youth.*|School.*|Amateur.*|League.*)$",'',m,flags=re.I)
        if z==m and not re.search(r'U-?\d|under|\bB\b',(re.search(r'\[\[([^|\]]*)',g[a]) or [0,''])[1],re.I): return tidy(m),True
        low=low or z
    if low: return tidy(low),False
    m=re.sub(r'\{\{.*?\}\}|\[\[(?:[^|\]]*\|)?|\]\]|\(.*?\)','',g.get('birth_place','')).split(',')[-1]
    m=tidy(m.strip(' .'));return (m if re.fullmatch(r"[A-Z][A-Za-z' ]+",m) else ''),False
for k,(d,o,bad) in WIKI.items():
    nm=re.sub(r' \(.*','',k);w={x for x in f(nm).split() if len(x)>2}
    if len(d)<3 or not (o or bad): continue
    h=[i for i in born.get('%04d-%02d-%02d'%tuple(d),[]) if same(info[i]['nm'],nm)]
    if any(i in P and hasPL(i) for i in h) or any(hasPL(i) and P[i]['yr'] in (0,d[0]) for i in idx.get(f(nm),[])): continue
    if any(i in P and hasPL(i) and abs(sum(r[2] for r in P[i]['rows'] if r[0]=='PL')-sum(x[1] for x in o))<=3 and (difflib.SequenceMatcher(None,f(info[i]['nm']),f(nm)).ratio()>.6 or sum(x[1] for x in o)>=20) for i in born.get('%04d-%02d-%02d'%tuple(d),[])): print('same person, other spelling',nm);continue
    todo.append(k);c_=career(CAREER.get(k) or [])
    if c_ and not (bad|{x[0] for x in o})<=c_[1]: c_=None
    if c_: o=[(t,a_,g_,y,y+1,0) for (t,y),(a_,g_) in c_[0].items() if a_];tabled+=1
    elif bad: left.append(nm);continue
    if not o: continue
    i=h[0] if h else next((i for i in idx.get(f(nm),[]) if P[i]['yr'] in (0,d[0])),None)
    if i is None: i=add(nm,country(FIELD[k])[0],[],d[0]);info[i]={'nm':nm};born['%04d-%02d-%02d'%tuple(d)].append(i)
    elif i>0: pl(i)
    if not P[i]['yr']: P[i]['yr']=d[0]
    if country(FIELD[k])[1] and P[i]['nat']!=country(FIELD[k])[0]: print('country',nm,P[i]['nat'],'->',country(FIELD[k])[0]);P[i]['nat']=country(FIELD[k])[0]
    s_=collections.defaultdict(lambda:[0,0])
    for t,a_,g_,lo,hi,_ in o:
        s_[t][0]+=a_;s_[t][1]+=g_
        WSTAY.append((i,t,(lo,hi)))
    P[i]['rows']+=[['PL',tn[t],a_,g_,-1] for t,(a_,g_) in s_.items()]
    WHAND[nm if nm not in WHAND else k]=i
    WTITLE[k]=i
    if f(P[i]['nm'])!=f(nm): print('listed as',P[i]['nm'],'- Wikipedia:',nm)
    if i<0:
        g=FIELD[k];z=g.get('position','').lower()
        hm=re.search(r'(\d)\.(\d\d)',g.get('height',''));b_=re.match(r'\[*([^|\],\n]*)',g.get('birth_place',''))
        pos=next((v for a_,v in (('goalkeeper','Goalkeeper'),('centre back','Centre-Back'),('centre-back','Centre-Back'),('central defender','Centre-Back'),('left back','Left-Back'),('left-back','Left-Back'),('right back','Right-Back'),('right-back','Right-Back'),('winger','Left Winger'),('striker','Centre-Forward'),('forward','Centre-Forward'),('defensive midfielder','Defensive Midfield'),('attacking midfielder','Attacking Midfield')) if a_ in z),'')
        WFACT[i]=(pos,'',float(hm[1]+hm[2]) if hm else 0,b_[1].strip() if b_ else '')
todo+=[k for k in BOX if re.sub(r' \(.*','',k) in {v['nm'] for i,v in P.items() if i<0 and hasPL(i)} and k not in todo] # hand-entered players, for ideas.py
(HERE/'raw'/'wiki_todo.json').write_text(json.dumps({'left':todo},ensure_ascii=False))
print('added from Wikipedia',len(WHAND),'(season tables read',tabled,') left out',len(left),'; run wiki_careers.py, then build again, if tables are missing for',sum(k not in CAREER for k in todo))
