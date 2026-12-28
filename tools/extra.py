E_='England'
# name|nat|birth|comp:club:apps:goals;...   (club empty = no club split)
X='''Alan Shearer|England|1970|PL:Blackburn Rovers:138:112;PL:Newcastle United:303:148;IN::63:30
Robbie Fowler|England|1975|PL:Liverpool FC:266:128;PL:Leeds United:30:14;PL:Manchester City:80:21;PL:Blackburn Rovers:3:0
Les Ferdinand|England|1966|PL:Queens Park Rangers:110:60;PL:Newcastle United:68:41;PL:Tottenham Hotspur:118:33;PL:West Ham United:14:2;PL:Leicester City:29:12;PL:Bolton Wanderers:12:1
Ian Wright|England|1963|PL:Arsenal FC:191:104;PL:West Ham United:22:9
Matt Le Tissier|England|1968|PL:Southampton FC:270:100
Emile Heskey|England|1978|PL:Leicester City:124:33;PL:Liverpool FC:150:39;PL:Birmingham City:68:14;PL:Wigan Athletic:82:15;PL:Aston Villa:92:9;IN::62:7
Ole Gunnar Solskjaer|Norway|1973|PL:Manchester United:235:91
Eric Cantona|France|1966|PL:Leeds United:13:6;PL:Manchester United:143:64
Dennis Bergkamp|Netherlands|1969|PL:Arsenal FC:315:87
Mark Viduka|Australia|1975|PL:Leeds United:130:60;PL:Middlesbrough FC:72:26;PL:Newcastle United:38:7
Duncan Ferguson|Scotland|1971|PL:Everton FC:239:60;PL:Newcastle United:30:8
Ray Parlour|England|1973|PL:Arsenal FC:333:21;PL:Middlesbrough FC:46:0
Martin Keown|England|1966|PL:Everton FC:13:0;PL:Arsenal FC:310:4
David Seaman|England|1963|PL:Arsenal FC:325:0;PL:Manchester City:19:0;IN::75:0
Gary McAllister|Scotland|1964|PL:Leeds United:151:24;PL:Coventry City:119:20;PL:Liverpool FC:55:5
Lee Dixon|England|1964|PL:Arsenal FC:305:10
Kenny Cunningham|Republic of Ireland|1971|PL:Wimbledon FC:201:0;PL:Birmingham City:134:0
Chris Perry|England|1973|PL:Wimbledon FC:167:2;PL:Tottenham Hotspur:120:3;PL:Charlton Athletic:76:3
Gary Kelly|Republic of Ireland|1974|PL:Leeds United:325:2
Jason Dodd|England|1970|PL:Southampton FC:329:10'''
for l in X.split('\n'):
    nm,nat,yr,rs=l.split('|');R=[]
    for z in rs.split(';'):
        c,k,a,g_=z.split(':')
        if k: assert k in set(tn.values),k
        R.append([c,k,int(a),int(g_),-1])
    i=find(nm,nat)
    if i is None: add(nm,nat,R,int(yr))
    else: print('already have',nm,P[i]['yr'],[r for r in P[i]['rows'] if r[0]=='PL'][:4])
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
tot('PL','''Kevin Davies|England|444|87;Lee Bowyer|England|397|57;Nigel Martyn|England|371|0;Robbie Savage|Wales|346|20;Gary Speed|Wales|534|81;David James|England|572|0
Aaron Hughes|Northern Ireland|455|5;Brad Friedel|United States|451|1;Shay Given|Republic of Ireland|446|0;Gareth Southgate|England|425|17;Richard Dunne|Republic of Ireland|421|10;Danny Murphy|England|417|52
Nicky Butt|England|411|29;Gary Neville|England|400|5;Damien Duff|Republic of Ireland|392|54;George Boateng|Netherlands|382|17;Joe Cole|England|378|46;Luke Young|England|377|9;Stephen Carr|Republic of Ireland|377|8
Dwight Yorke|Trinidad and Tobago|375|123;Paul Robinson|England|372|1;Roy Keane|Republic of Ireland|366|39;David Unsworth|England|364|38;Scott Parker|England|363|24;Trevor Sinclair|England|360|52;Rory Delap|Republic of Ireland|359|23
Ugo Ehiogu|England|355|19;Nigel Winterburn|England|352|5;Steve Watson|England|351|26;Nick Barmby|England|343|54;Tim Sherwood|England|341|36;James Beattie|England|329|90;Denis Irwin|Republic of Ireland|328|18;Graeme Le Saux|England|327|12
Kevin Campbell|England|325|82;Paul Konchesky|England|321|8;Peter Atherton|England|318|9;Paul Telfer|Scotland|318|7;Darren Anderton|England|317|38;Wayne Bridge|England|315|3;Dion Dublin|England|312|111;Ian Walker|England|312|0
Peter Schmeichel|Denmark|310|1;Patrick Vieira|France|307|32;Paul Ince|England|306|42;Alan Wright|England|304|5;Nolberto Solano|Peru|302|49;Garry Flitcroft|England|300|24;Gavin McCann|England|300|12
Peter Crouch|England|468|108;Darren Bent|England|276|106;Didier Drogba|Ivory Coast|254|104;Teddy Sheringham|England|418|146''')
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
