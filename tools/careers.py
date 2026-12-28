# Reads Premier League games and goals, season by season, from Wikipedia career tables. Used by missing.py.
def clean(s):
    s=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->|<sup>.*?</sup>','',s,flags=re.S)
    for _ in range(3): s=re.sub(r'\{\{[^{}]*\}\}','',s)
    return s
def grid(t):
    # a wikitable as rows of cells, with rowspan and colspan filled in
    G=[];carry={}
    for block in re.split(r'\n\|-[^\n]*',clean(t)):
        cells=[];h=False
        for l in block.split('\n'):
            l=l.strip()
            if l[:2] in ('|}','|+','{|') or not l: continue
            if l[0] in '|!': cells+=re.split(r'\|\||!!' if l[0]=='!' else r'\|\|',l[1:])
            elif cells: cells[-1]+=' '+l
        if not cells: continue
        row=[];c=0
        def fill():
            nonlocal c
            while c in carry:
                v,n=carry[c];row.append(v);carry.pop(c)
                if n>1: carry[c]=(v,n-1)
                c+=1
        # carried cells must not be used twice in one row, so new spans are added afterwards
        new_={}
        for x in cells:
            fill();a='';m=re.match(r'^((?:[^\[\]|]|\[\[[^\]]*\]\])*?)\|(?!\|)(.*)$',x,re.S)
            if m and '=' in m[1]: a,x=m[1],m[2]
            rs=int((re.search(r'rowspan\s*=\s*"?\s*(\d+)',a) or [0,1])[1]);cs=int((re.search(r'colspan\s*=\s*"?\s*(\d+)',a) or [0,1])[1])
            for _ in range(cs):
                row.append(x.strip())
                if rs>1: new_[c]=(x.strip(),rs-1)
                c+=1
        fill();carry.update(new_)
        if row: G.append(row)
    return G
txt=lambda s:re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',s).replace("'",'').strip()
def career(tables):
    # ({(club, season): [games, goals]}, clubs in the table), or None when the table cannot be read
    out={};seen=set();read_=False
    for t in tables:
        G=grid(t)
        for n in range(min(3,len(G)-1)):
            a=[txt(x).lower() for x in G[n]];b=[txt(x).lower() for x in G[n+1]]
            if any(x.startswith(('club','team')) for x in a) and any(x.startswith('season') for x in a) and any(re.match(r'app|pld|games',x) for x in b): break
        else: continue
        kc=next(i for i,x in enumerate(a) if x.startswith(('club','team')));ks=next(i for i,x in enumerate(a) if x.startswith('season'))
        ka=next((i for i in range(min(len(a),len(b))) if 'league' in a[i] and 'cup' not in a[i] and re.match(r'app|pld|games',b[i])),None)
        if ka is None: continue
        read_=True
        for r in G[n+2:]:
            if len(r)<=ka+1: continue
            m=re.match(r'\D{0,3}(\d{4})\s*[–\-/]',txt(r[ks]));l=re.search(r'\[\[([^|\]]*)',r[kc]);k=CK.get(ck(l[1] if l else '')) or CK.get(ck(re.sub(r'\(.*','',txt(r[kc]))))
            if m and k is not None: seen.add(k)
            if not m or k is None or int(m[1]) not in INPL[k]: continue
            v=[re.match(r'\D{0,2}(\d+)',txt(x)) for x in r[ka:ka+2]]
            if v[0] is None:
                if txt(r[ka]) not in ('','–','-','—'): return None
                continue
            if int(v[0][1])>42: return None
            o=out.setdefault((k,int(m[1])),[0,0]);o[0]+=int(v[0][1]);o[1]+=int(v[1][1]) if v[1] else 0
    return (out,seen) if read_ else None
