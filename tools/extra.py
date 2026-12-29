E_='England'
# name|nat|birth|comp:club:apps:goals;...   (club empty = no club split)
X='''Alan Shearer|England|1970|IN::63:30
Emile Heskey|England|1978|IN::62:7
David Seaman|England|1963|IN::75:0'''
for l in X.split('\n'):
    nm,nat,yr,rs=l.split('|');R=[]
    for z in rs.split(';'):
        c,k,a,g_=z.split(':')
        if k: assert k in set(tn.values),k
        R.append([c,k,int(a),int(g_),-1])
    i=find(nm,nat)
    if i is not None: P[i]['rows']+=[r for r in R if r[0] not in {x[0] for x in P[i]['rows']}]
    elif R: add(nm,nat,R,int(yr))
# league totals only
def tot(c,txt):
    a=[]
    for l in txt.strip().split('\n'):
        for e in l.split(';'):
            nm,nat,ap,go=e.split('|');i=find(nm,None,c)
            if i is not None and P[i]['yr'] and P[i]['yr']<1950: i=None
            h=[r for r in P[i]['rows'] if r[0]==c] if i is not None else []
            if h:
                d=(int(ap)-sum(r[2] for r in h),int(go)-sum(r[3] for r in h))
                if c!='IN' and (d[0]>200 or d[1]>100): add(nm,nat,[[c,'',int(ap),int(go),-1]]);print('namesake',nm)
                elif c!='IN' and (d[0]>25 or d[1]>8): 
                    print('short',c,nm,d); P[i]['rows']=[r for r in P[i]['rows'] if r[0]!=c]+[[c,'',int(ap),int(go),-1]]
            elif i is not None and (P[i]['nat']==nat): P[i]['rows'].append([c,'',int(ap),int(go),-1])
            else: add(nm,nat,[[c,'',int(ap),int(go),-1]]);a.append(nm)
    print(c,'added',a)
tot('SA','''José Altafini|Italy|459|216;Roberto Baggio|Italy|452|205;Giuseppe Signori|Italy|344|188;Alberto Gilardino|Italy|514|188;Gabriel Batistuta|Argentina|318|183;Giuseppe Savoldi|Italy|405|168;Roberto Boninsegna|Italy|363|162;Luca Toni|Italy|344|157
Gigi Riva|Italy|289|156;Roberto Mancini|Italy|541|156;Paolo Pulici|Italy|401|142;Enrico Chiesa|Italy|380|138;Roberto Pruzzo|Italy|331|133;Alessandro Altobelli|Italy|337|132;Francesco Graziani|Italy|352|130;Roberto Bettega|Italy|321|129
Gianni Rivera|Italy|524|128;Gianluca Vialli|Italy|325|123;Abel Balbo|Argentina|253|117;Alessandro Mazzola|Italy|415|116;Nicola Amoruso|Italy|380|113;Bruno Giordano|Italy|317|109;Pietro Anastasi|Italy|339|105;Fabrizio Miccoli|Italy|259|103;Adrian Mutu|Romania|271|103
Sergio Clerici|Brazil|335|103;Oliver Bierhoff|Germany|219|102;Tommaso Rocchi|Italy|322|102;Pietro Paolo Virdis|Italy|365|102;Pierino Prati|Italy|233|100;Antonio Cassano|Italy|399|111;Edin Džeko|Bosnia-Herzegovina|279|107;Dries Mertens|Belgium|295|113;Edinson Cavani|Uruguay|213|112''')
tot('LL','''Telmo Zarra|Spain|277|251;Hugo Sánchez|Mexico|347|234;Alfredo Di Stéfano|Argentina|329|227;Quini|Spain|448|219;Pahiño|Spain|278|212;Santillana|Spain|461|186;Guillermo Gorostiza|Spain|255|183;Juan Arza|Spain|349|182;Samuel Eto'o|Cameroon|280|162
Luis Aragonés|Spain|360|160;Ferenc Puskás|Hungary|180|156;Julio Salinas|Spain|417|152;José Mari Bakero|Spain|484|139;László Kubala|Hungary|215|138;Jesús María Satrústegui|Spain|297|133;Ismael Urzaiz|Spain|438|133;Lyuboslav Penev|Bulgaria|305|129;Paco Gento|Spain|437|129
Mario Kempes|Argentina|222|126;Emilio Butragueño|Spain|341|123;Pirri|Spain|417|123;Amancio|Spain|344|119;Roberto López Ufarte|Spain|418|112;Carlos Muñoz|Spain|314|111;José Ángel Ziganda|Spain|381|111;Pichi Alonso|Spain|261|107;Meho Kodro|Bosnia-Herzegovina|263|105;Fernando Hierro|Spain|497|105
Luis Enrique|Spain|400|103;Manuel Sarabia|Spain|363|102;Julen Guerrero|Spain|372|101;Gerard Moreno|Spain|354|133''')
tot('BL','''Gerd Müller|Germany|427|365;Klaus Fischer|Germany|535|268;Jupp Heynckes|Germany|369|220;Manfred Burgsmüller|Germany|447|213;Ulf Kirsten|Germany|350|181;Stefan Kuntz|Germany|449|179;Dieter Müller|Germany|303|177;Klaus Allofs|Germany|424|177;Hannes Löhr|Germany|381|166
Karl-Heinz Rummenigge|Germany|310|162;Bernd Hölzenbein|Germany|420|160;Fritz Walter|Germany|348|157;Thomas Allofs|Germany|378|148;Bernd Nickel|Germany|426|141;Uwe Seeler|Germany|239|137;Horst Hrubesch|Germany|224|136;Giovane Élber|Brazil|260|133;Rudi Völler|Germany|232|132
Michael Zorc|Germany|463|131;Karl Allgöwer|Germany|338|129;Dieter Hoeneß|Germany|288|127;Martin Max|Germany|396|126;Frank Mill|Germany|387|123;Lothar Matthäus|Germany|464|121;Roland Wohlfarth|Germany|287|120;Pierre Littbarski|Germany|406|116;Jürgen Klinsmann|Germany|221|110
Andreas Möller|Germany|429|110;Jürgen Grabowski|Germany|441|109;Fredi Bobic|Germany|285|108;Uwe Rahn|Germany|318|107;Stéphane Chapuisat|Switzerland|228|106;Marco Bode|Germany|379|101;Thomas von Heesen|Germany|378|100''')
tot('IN','''Peter Shilton|England|125|0;Bobby Moore|England|108|2;Bobby Charlton|England|106|49;Billy Wright|England|105|3;Bryan Robson|England|90|26;Kenny Sansom|England|86|1;Gary Neville|England|85|0;Ray Wilkins|England|84|3;Rio Ferdinand|England|81|3
Gary Lineker|England|80|48;John Barnes|England|79|11;Stuart Pearce|England|78|5;John Terry|England|78|6;Terry Butcher|England|77|3;Tom Finney|England|76|30;Gordon Banks|England|73|0;Sol Campbell|England|73|1;Alan Ball|England|72|8;Martin Peters|England|67|20
Tony Adams|England|66|5;Paul Scholes|England|66|14;Kevin Keegan|England|63|21;Emlyn Hughes|England|62|1;Chris Waddle|England|62|6;David Platt|England|62|27;Ray Clemence|England|61|0;Peter Beardsley|England|59|9;Des Walker|England|59|0;Phil Neville|England|59|0
Jimmy Greaves|England|57|44;Paul Gascoigne|England|57|10;Gareth Southgate|England|57|2;Johnny Haynes|England|56|18;Stanley Matthews|England|54|11;Glenn Hoddle|England|53|8;Paul Ince|England|53|2;Trevor Francis|England|52|12;Phil Neal|England|50|5''')
