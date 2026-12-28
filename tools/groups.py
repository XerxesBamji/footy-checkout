# Groups of players and extra numbers for the random questions, run by build.py.
# Teammates: two players count if both played for the club
# that season and their stays overlapped by two weeks or more. Internationals are not covered.
STARS='''Emile Heskey,Peter Crouch,Robbie Keane,Michael Owen,Nicolas Anelka,Craig Bellamy,Jermain Defoe,Steven Gerrard,Frank Lampard,Wayne Rooney,Cristiano Ronaldo,Lionel Messi,Zlatan Ibrahimović,Thierry Henry,Didier Drogba,Jamie Vardy,Harry Kane,Mohamed Salah,James Milner,Ashley Young,Joe Cole,Rio Ferdinand,John Terry,David Beckham,Paul Scholes,Ryan Giggs,Jamie Carragher,Fernando Torres,Luis Suárez,Mario Balotelli,Carlos Tevez,Dimitar Berbatov,Darren Bent,Andy Carroll,Kevin Nolan,Jay-Jay Okocha,Louis Saha,Tim Cahill,Tim Howard,Mikel Arteta,Cesc Fàbregas,Robin van Persie,Theo Walcott,Aaron Lennon,Gareth Bale,Luka Modrić,Kyle Walker,Joe Hart,Shaun Wright-Phillips,Scott Parker,Gareth Barry,Stewart Downing,Mark Noble,Jack Grealish,Danny Ings,Danny Welbeck,Daniel Sturridge,Raheem Sterling,Jordan Henderson,Eden Hazard,Sergio Agüero,Vincent Kompany,Kevin De Bruyne,Virgil van Dijk,Christian Eriksen,Marouane Fellaini,Romelu Lukaku,Olivier Giroud,Mesut Özil,Alexis Sánchez,Paul Pogba,Edinson Cavani,Neymar,Kylian Mbappé,Karim Benzema,Sergio Ramos,Andrea Pirlo,Ronaldinho,Andriy Shevchenko,Hernán Crespo,Robert Lewandowski,Antoine Griezmann,Dirk Kuyt,Xabi Alonso,Javier Mascherano,Charlie Adam,Grant Holt,Rickie Lambert,Troy Deeney,Glenn Murray,Callum Wilson,Chris Wood,Bukayo Saka,Marcus Rashford,Harry Maguire,Phil Jones,Jonjo Shelvey,Demba Ba,Harry Kewell,Mark Viduka,Shay Given,Jussi Jääskeläinen,David James,Brad Friedel,Kevin Phillips,Bobby Zamora,Clint Dempsey,Damien Duff,Danny Murphy,Jack Wilshere,Wilfried Zaha,Christian Benteke,Gabriel Agbonlahor,Ross Barkley,Dele Alli,Jesse Lingard,Roy Keane,Patrick Vieira,Dwight Yorke,Sol Campbell,Ruud van Nistelrooy,Edgar Davids,Emmanuel Adebayor,William Gallas,Ashley Cole,Glen Johnson,Pepe Reina,Alan Shearer,Gianluigi Buffon,Iker Casillas,Xavi,Andrés Iniesta,Gerard Piqué,Carles Puyol,Dani Alves,Philipp Lahm,Thomas Müller,Manuel Neuer,Arjen Robben,Franck Ribéry,Toni Kroos,Sergio Busquets,Raúl,Luís Figo,Zinédine Zidane,Paolo Maldini,Alessandro Del Piero,Francesco Totti,Clarence Seedorf,Marek Hamsik,Petr Cech,Edwin van der Sar,Nemanja Matic,Willian,Juan Mata,Pedro,Ángel Di María,Radamel Falcao,Diego Costa,Gonzalo Higuaín,Álvaro Morata,Bruno Fernandes,Erling Haaland,Marco Reus,Mats Hummels,Jadon Sancho,Phil Foden,Bernardo Silva,İlkay Gündoğan,Riyad Mahrez,Kasper Schmeichel,Leighton Baines,Phil Jagielka,Séamus Coleman,Richarlison,Jordan Pickford,Adam Lallana,Michail Antonio,Jarrod Bowen,Dimitri Payet,Aaron Cresswell,Ollie Watkins,Emiliano Martínez,John McGinn,Tyrone Mings,Teemu Pukki,Shane Long,Jonathan Walters,Ryan Shawcross,Charlie Austin,Lewis Dunk,Pascal Groß,Matt Ritchie,Allan Saint-Maximin,Kieran Trippier,Nolberto Solano,Joey Barton,Stephen Ireland,Micah Richards,Nedum Onuoha,Richard Dunne,Robbie Savage,Muzzy Izzet,Neil Lennon,Gary Neville,Phil Neville,Nicky Butt,Andy Cole,Teddy Sheringham,Jimmy Floyd Hasselbaink,Eidur Gudjohnsen,Gianfranco Zola,Claude Makélélé,Michael Ballack,Florent Malouda,Gilberto Silva,Robert Pirès,Jens Lehmann,Tomas Rosicky,Aaron Ramsey,Laurent Koscielny,Per Mertesacker,Granit Xhaka,Pierre-Emerick Aubameyang,Alexandre Lacazette'''.split(',')
# Players typed in by hand in extra.py have no seasons in the source, so their stays are listed here: club:from:to
STAYS='''Alan Shearer|Blackburn Rovers:1992-07:1996-07;Newcastle United:1996-07:2006-06
Robbie Fowler|Liverpool FC:1993-07:2001-11;Leeds United:2001-11:2003-01;Manchester City:2003-01:2006-01;Liverpool FC:2006-01:2007-06;Blackburn Rovers:2008-09:2008-12
Les Ferdinand|Queens Park Rangers:1992-07:1995-06;Newcastle United:1995-07:1997-07;Tottenham Hotspur:1997-07:2003-01;West Ham United:2003-01:2003-06;Leicester City:2003-07:2004-06;Bolton Wanderers:2004-07:2005-01
Ian Wright|Arsenal FC:1992-07:1998-06;West Ham United:1998-07:1999-10
Matt Le Tissier|Southampton FC:1992-07:2002-06
Emile Heskey|Leicester City:1995-03:2000-03;Liverpool FC:2000-03:2004-06;Birmingham City:2004-07:2006-06;Wigan Athletic:2006-07:2009-01;Aston Villa:2009-01:2012-06;Bolton Wanderers:2014-12:2016-06
Eric Cantona|Leeds United:1992-07:1992-11;Manchester United:1992-11:1997-06
Dennis Bergkamp|Arsenal FC:1995-07:2006-06
Mark Viduka|Leeds United:2000-07:2004-06;Middlesbrough FC:2004-07:2007-06;Newcastle United:2007-07:2009-06
Duncan Ferguson|Everton FC:1994-10:1998-11;Newcastle United:1998-11:2000-08;Everton FC:2000-08:2006-06
Ray Parlour|Arsenal FC:1992-07:2004-06;Middlesbrough FC:2004-07:2007-01
Martin Keown|Everton FC:1992-07:1993-02;Arsenal FC:1993-02:2004-06
David Seaman|Arsenal FC:1992-07:2003-06;Manchester City:2003-07:2004-01
Gary McAllister|Leeds United:1992-07:1996-06;Coventry City:1996-07:2000-06;Liverpool FC:2000-07:2002-06
Lee Dixon|Arsenal FC:1992-07:2002-06
Kenny Cunningham|Wimbledon FC:1994-11:2002-06;Birmingham City:2002-07:2006-06
Chris Perry|Wimbledon FC:1993-07:1999-06;Tottenham Hotspur:1999-07:2003-08;Charlton Athletic:2003-09:2005-06
Jason Dodd|Southampton FC:1992-07:2005-01
Kevin Davies|Southampton FC:1997-07:1998-05;Blackburn Rovers:1998-07:1999-08;Southampton FC:1999-08:2003-06;Bolton Wanderers:2003-07:2013-06
Lee Bowyer|Charlton Athletic:1994-07:1996-06;Leeds United:1996-07:2003-01;West Ham United:2003-01:2003-06;Newcastle United:2003-07:2006-06;West Ham United:2006-07:2009-01;Birmingham City:2009-01:2011-06
Nigel Martyn|Crystal Palace:1992-07:1996-06;Leeds United:1996-07:2003-08;Everton FC:2003-09:2006-06
Stephen Carr|Tottenham Hotspur:1993-07:2004-08;Newcastle United:2004-08:2008-06;Birmingham City:2009-02:2013-06
Steve Watson|Newcastle United:1992-07:1998-10;Aston Villa:1998-10:2000-07;Everton FC:2000-07:2005-06;West Bromwich Albion:2005-07:2007-01
Nick Barmby|Tottenham Hotspur:1992-07:1995-07;Middlesbrough FC:1995-08:1996-10;Everton FC:1996-11:2000-07;Liverpool FC:2000-07:2002-08;Leeds United:2002-08:2004-06
Paul Telfer|Coventry City:1995-07:2001-10;Southampton FC:2001-11:2005-06'''
day=lambda t:pd.Timestamp(t).toordinal()
moves=collections.defaultdict(list)
h=pd.read_csv(D+'transfer_history.csv',usecols=['player_id','transfer_date','from_team_id','to_team_id']).dropna()
for i,d,a,b_ in h.sort_values('transfer_date').itertuples(index=False): moves[i].append((day(d),a,b_))
def stays(i,t,lo,hi):
    # the parts of one season that player i spent at team t, by transfer dates; all of it when there are none
    o=[];at=None;seen=0
    for d,a,b_ in moves.get(i,[]):
        if a==t and b_!=t:
            o.append((at if seen and at is not None else lo if not seen else d,d));at=None;seen=1
        elif b_==t and a!=t: at=d;seen=1
    if at is not None: o.append((at,hi))
    o=[(max(x,lo),min(y,hi)) for x,y in o];o=[(x,y) for x,y in o if y>x]
    return o or [(lo,hi)]
team=collections.defaultdict(list);mine=collections.defaultdict(list)
def put(i,t,s): team[t].append((i,)+s);mine[i].append((t,)+s)
u=p[(p.nb_on_pitch>0)&(p.season_name!='25/26')&p.player_id.isin(list(P))][['player_id','team_id','season_name']].drop_duplicates()
for i,t,s in u.itertuples(index=False):
    if '/' in s: y=int(s[:2]);y+=1900 if y>40 else 2000;lo,hi=day(f'{y}-07-01'),day(f'{y+1}-06-30')
    else: lo,hi=day(s+'-01-01'),day(s+'-12-31')
    for x in stays(i,t,lo,hi): put(i,t,x)
tid={}
for t,k in tn.items(): tid.setdefault(k,t)
hand={v['nm']:i for i,v in P.items() if i<0 and any(r[0]=='PL' for r in v['rows'])}
for l in STAYS.split('\n'):
    nm,z=l.split('|')
    for e in z.split(';'):
        k,a,b_=e.split(':');put(hand[nm],tid[k],(day(a+'-01'),(pd.Timestamp(b_+'-01')+pd.offsets.MonthEnd()).toordinal()))
for i,t,(lo,hi) in WSTAY: put(i,t,(day(f'{lo}-07-01'),day(f'{hi}-06-30')) if hi>lo else (day(f'{lo}-01-01'),day(f'{lo}-12-31')))
hand={**WHAND,**hand}
GROUPS=collections.defaultdict(dict)
# STARS come first, then everyone well known by the numbers: a long Premier League, Champions League or England career
got=lambda v,c:sum(r[2] for r in v['rows'] if r[0]==c and r[2]>0)
known={i for i,v in P.items() if mine[i] and (got(v,'PL')>=230 or got(v,'CL')>=75 or (v['nat']=='England' and got(v,'IN')>=20 and got(v,'PL')>=100))}
STARS+=sorted({P[i]['nm'] for i in known if len(idx[f(P[i]['nm'])])==1}-set(STARS))
for nm in STARS:
    i=hand.get(nm) or find(nm)
    if i is None or not mine[i]: print('no seasons for',nm);continue
    GROUPS['mate'][P[i]['nm']]={j for t,lo,hi in mine[i] for j,x,y in team[t] if j!=i and min(hi,y)-max(lo,x)>=14}

for (y,n_),x in SQUAD.items():
    if y>=1990: GROUPS['wcy'].setdefault(str(y),set()).update(x);GROUPS['wcn'].setdefault(n_.replace('West Germany','Germany'),set()).update(x)
for (y,n_),x in EURO.items(): GROUPS['eury'].setdefault(str(y),set()).update(x);GROUPS['eurn'].setdefault(n_,set()).update(x)
GROUPS['eurn']={k:v for k,v in GROUPS['eurn'].items() if len(v)>=60}
GROUPS['award']=AWARD
for nm in STARS:
    i=hand.get(nm) or find(nm);x=set().union(*[x for x in [*SQUAD.values(),*EURO.values()] if i in x])-{i}
    if len(x)>=40: GROUPS['wcmate'][P[i]['nm']]=x
GROUPS['wcn']={k:v for k,v in GROUPS['wcn'].items() if len(v)>=60}
EURWIN={1996:'Germany',2000:'France',2004:'Greece',2008:'Spain',2012:'Spain',2016:'Portugal',2020:'Italy',2024:'Spain'}
assert all(EURO[k] for k in EURWIN.items())
GROUPS['won']['Euros']=set().union(*[EURO[k] for k in EURWIN.items()])
GROUPS['won']['World Cup']=set().union(*[SQUAD[k] for k in WCWIN.items()])

# Managers' spells: club:from:to. Players count if they played for the club that season and were there under them.
BOSSES='''Alex Ferguson|Manchester United:1992-07:2013-06
Arsène Wenger|Arsenal FC:1996-10:2018-06
José Mourinho|FC Porto:2002-01:2004-06;Chelsea FC:2004-07:2007-09;Inter Milan:2008-07:2010-06;Real Madrid:2010-07:2013-06;Chelsea FC:2013-07:2015-12;Manchester United:2016-07:2018-12;Tottenham Hotspur:2019-11:2021-04;AS Roma:2021-07:2024-01
Pep Guardiola|FC Barcelona:2008-07:2012-06;Bayern Munich:2013-07:2016-06;Manchester City:2016-07:2025-06
Jürgen Klopp|1.FSV Mainz 05:2001-03:2008-06;Borussia Dortmund:2008-07:2015-06;Liverpool FC:2015-10:2024-06
Carlo Ancelotti|Parma Calcio 1913:1996-07:1998-06;Juventus FC:1999-02:2001-06;AC Milan:2001-11:2009-06;Chelsea FC:2009-07:2011-05;Paris Saint-Germain:2012-01:2013-06;Real Madrid:2013-07:2015-05;Bayern Munich:2016-07:2017-09;SSC Napoli:2018-07:2019-12;Everton FC:2019-12:2021-05;Real Madrid:2021-07:2025-05
Rafael Benítez|Valencia CF:2001-07:2004-06;Liverpool FC:2004-07:2010-06;Inter Milan:2010-07:2010-12;Chelsea FC:2012-11:2013-05;SSC Napoli:2013-07:2015-05;Real Madrid:2015-07:2015-12;Newcastle United:2016-03:2019-06;Everton FC:2021-07:2022-01;Celta de Vigo:2023-07:2024-03
Harry Redknapp|West Ham United:1994-08:2001-05;Portsmouth FC:2002-03:2004-11;Southampton FC:2004-12:2005-11;Portsmouth FC:2005-12:2008-10;Tottenham Hotspur:2008-11:2012-06;Queens Park Rangers:2012-12:2015-01
Sam Allardyce|Bolton Wanderers:1999-10:2007-04;Newcastle United:2007-07:2007-12;Blackburn Rovers:2009-01:2010-11;West Ham United:2011-07:2015-05;Sunderland AFC:2015-10:2016-06;Crystal Palace:2017-01:2017-05;Everton FC:2017-12:2018-05;West Bromwich Albion:2021-01:2021-05
David Moyes|Preston North End:1998-01:2002-02;Everton FC:2002-03:2013-06;Manchester United:2013-07:2014-04;Real Sociedad:2014-11:2015-10;Sunderland AFC:2016-08:2017-05;West Ham United:2017-11:2018-05;West Ham United:2020-01:2024-05;Everton FC:2025-01:2025-06
Tony Pulis|Stoke City:2002-11:2005-06;Stoke City:2006-07:2013-05;Crystal Palace:2013-12:2014-07;West Bromwich Albion:2015-01:2017-11;Middlesbrough FC:2018-01:2019-05
Roy Hodgson|Inter Milan:1995-10:1997-05;Blackburn Rovers:1997-07:1998-11;Fulham FC:2008-01:2010-06;Liverpool FC:2010-07:2010-12;West Bromwich Albion:2011-02:2012-05;Crystal Palace:2017-09:2021-05;Watford FC:2022-02:2022-05;Crystal Palace:2023-04:2024-01
Mark Hughes|Blackburn Rovers:2004-10:2008-05;Manchester City:2008-07:2009-12;Fulham FC:2010-08:2011-05;Queens Park Rangers:2012-01:2012-11;Stoke City:2013-07:2017-12;Southampton FC:2018-03:2018-11
Steve Bruce|Birmingham City:2001-12:2007-10;Wigan Athletic:2007-12:2009-05;Sunderland AFC:2009-07:2011-11;Hull City:2012-07:2016-06;Aston Villa:2016-10:2018-09;Newcastle United:2019-07:2021-10;West Bromwich Albion:2022-02:2022-09
Martin O'Neill|Leicester City:1996-01:2000-05;Celtic FC:2000-07:2005-05;Aston Villa:2006-08:2010-07;Sunderland AFC:2011-12:2013-03;Nottingham Forest:2019-02:2019-06
Gérard Houllier|Liverpool FC:1998-07:2004-05;Olympique Lyon:2005-07:2007-05;Aston Villa:2010-10:2011-05
Claudio Ranieri|Chelsea FC:2000-09:2004-05;Valencia CF:2004-07:2005-02;Juventus FC:2007-07:2009-04;AS Roma:2009-09:2011-02;Inter Milan:2011-10:2012-03;AS Monaco:2012-07:2014-05;Leicester City:2015-07:2017-02;Fulham FC:2018-12:2019-02;Watford FC:2021-10:2022-01;AS Roma:2024-12:2025-05
Brendan Rodgers|Swansea City:2010-07:2012-05;Liverpool FC:2012-07:2015-09;Celtic FC:2016-07:2019-02;Leicester City:2019-03:2023-03;Celtic FC:2023-07:2025-06
Mauricio Pochettino|RCD Espanyol Barcelona:2009-01:2012-11;Southampton FC:2013-02:2014-05;Tottenham Hotspur:2014-07:2019-11;Paris Saint-Germain:2021-01:2022-06;Chelsea FC:2023-07:2024-05
Eddie Howe|AFC Bournemouth:2012-10:2020-07;Newcastle United:2021-11:2025-06
Sean Dyche|Watford FC:2011-07:2012-06;Burnley FC:2012-11:2022-04;Everton FC:2023-02:2025-01
Antonio Conte|Juventus FC:2011-07:2014-06;Chelsea FC:2016-07:2018-06;Inter Milan:2019-07:2021-05;Tottenham Hotspur:2021-11:2023-03;SSC Napoli:2024-07:2025-06
Thomas Tuchel|1.FSV Mainz 05:2009-08:2014-05;Borussia Dortmund:2015-07:2017-05;Paris Saint-Germain:2018-07:2020-12;Chelsea FC:2021-02:2022-08;Bayern Munich:2023-04:2024-05
Roberto Mancini|ACF Fiorentina:2001-03:2001-12;SS Lazio:2002-07:2004-06;Inter Milan:2004-07:2008-05;Manchester City:2010-01:2013-05;Galatasaray:2013-10:2014-05;Inter Milan:2014-11:2016-07
Kevin Keegan|Newcastle United:1992-07:1996-12;Manchester City:2001-07:2005-02;Newcastle United:2008-02:2008-08
Bobby Robson|FC Porto:1994-02:1996-06;FC Barcelona:1996-07:1997-06;PSV Eindhoven:1998-07:1999-06;Newcastle United:1999-09:2004-08
Graeme Souness|Liverpool FC:1992-07:1994-01;Southampton FC:1996-07:1997-05;Blackburn Rovers:2000-03:2004-08;Newcastle United:2004-09:2006-01
Alan Curbishley|Charlton Athletic:1992-07:2006-05;West Ham United:2007-01:2008-08
Roberto Martínez|Swansea City:2007-07:2009-05;Wigan Athletic:2009-07:2013-05;Everton FC:2013-07:2016-05
Neil Warnock|Sheffield United:1999-12:2007-05;Crystal Palace:2007-10:2010-02;Queens Park Rangers:2010-03:2011-12;Leeds United:2012-03:2013-03;Crystal Palace:2014-09:2014-12;Cardiff City:2016-10:2019-10;Middlesbrough FC:2020-07:2021-10
Gordon Strachan|Coventry City:1996-11:2001-08;Southampton FC:2001-11:2004-02;Celtic FC:2005-07:2009-05;Middlesbrough FC:2009-11:2010-09
Unai Emery|Valencia CF:2008-07:2012-05;Sevilla FC:2013-02:2016-05;Paris Saint-Germain:2016-07:2018-05;Arsenal FC:2018-07:2019-11;Villarreal CF:2020-08:2022-10;Aston Villa:2022-11:2025-06
Louis van Gaal|Ajax Amsterdam:1992-07:1997-06;FC Barcelona:1997-07:2000-05;FC Barcelona:2002-07:2003-01;AZ Alkmaar:2005-07:2009-05;Bayern Munich:2009-07:2011-03;Manchester United:2014-07:2016-05
Manuel Pellegrini|Villarreal CF:2004-07:2009-05;Real Madrid:2009-07:2010-05;Málaga CF:2010-11:2013-05;Manchester City:2013-07:2016-05;West Ham United:2018-07:2019-12;Real Betis Balompié:2020-08:2025-06
Mikel Arteta|Arsenal FC:2020-01:2025-06
Diego Simeone|Atlético de Madrid:2012-01:2025-06
Kenny Dalglish|Blackburn Rovers:1992-07:1995-06;Newcastle United:1997-02:1998-08;Liverpool FC:2011-01:2012-05
George Graham|Arsenal FC:1992-07:1995-01;Leeds United:1996-09:1998-09;Tottenham Hotspur:1998-10:2001-02
David O'Leary|Leeds United:1998-10:2002-06;Aston Villa:2003-07:2006-06
Steve McClaren|Middlesbrough FC:2001-07:2006-05;Twente Enschede FC:2008-07:2010-05;VfL Wolfsburg:2010-07:2011-01;Newcastle United:2015-07:2016-02
Graham Potter|Swansea City:2018-07:2019-05;Brighton & Hove Albion:2019-07:2022-08;Chelsea FC:2022-10:2023-03;West Ham United:2025-01:2025-06
Nuno Espírito Santo|Valencia CF:2014-07:2015-11;FC Porto:2016-07:2017-05;Wolverhampton Wanderers:2017-07:2021-05;Tottenham Hotspur:2021-07:2021-10;Nottingham Forest:2024-01:2025-06
Marco Silva|Hull City:2017-01:2017-05;Watford FC:2017-07:2018-01;Everton FC:2018-07:2019-11;Fulham FC:2021-07:2025-06
Paul Lambert|Norwich City:2009-09:2012-05;Aston Villa:2012-07:2015-01
Martin Jol|Tottenham Hotspur:2004-11:2007-10;Hamburger SV:2008-07:2009-05;Ajax Amsterdam:2009-07:2010-11;Fulham FC:2011-07:2013-11'''
mend=lambda t:(pd.Timestamp(t+'-01')+pd.offsets.MonthEnd()).toordinal()
for l in BOSSES.split('\n'):
    nm,z=l.split('|')
    GROUPS['boss'][nm]={j for e in z.split(';') for k,a,b_ in [e.split(':')] for j,x,y in team[tid[k]] if min(mend(b_),y)-max(day(a+'-01'),x)>=14}

# Winners, one club per season from 1992/93: anyone who played in that competition for them that season
MU,ARS,CHE,MC,LIV='Manchester United','Arsenal FC','Chelsea FC','Manchester City','Liverpool FC';RM,BA,MI,BM='Real Madrid','FC Barcelona','AC Milan','Bayern Munich'
PLW=[MU,MU,'Blackburn Rovers',MU,MU,ARS,MU,MU,MU,ARS,MU,ARS,CHE,CHE,MU,MU,MU,CHE,MU,MC,MU,MC,CHE,'Leicester City',CHE,MC,MC,LIV,MC,MC,MC,MC,LIV]
CLW=['Olympique Marseille',MI,'Ajax Amsterdam','Juventus FC','Borussia Dortmund',RM,MU,RM,BM,RM,MI,'FC Porto',LIV,BA,MI,MU,BA,'Inter Milan',BA,CHE,BM,RM,BA,RM,RM,RM,LIV,BM,CHE,RM,MC,RM,'Paris Saint-Germain']
assert len(PLW)==len(CLW)==33
for nm,cc,W in [('Premier League','PL',PLW),('Champions League','CL',CLW)]:
    w={(y+1992,tid[k]) for y,k in enumerate(W)}
    z=q[q.c==cc];g_={i for i,y,t in z[['player_id','ys','team_id']].itertuples(index=False) if (y,t) in w}
    if cc=='PL': g_|={i for i in hand.values() for t,lo,hi in mine[i] for y,k in w if k==t and min(hi,day(f'{y+1}-05-31'))-max(lo,day(f'{y}-08-01'))>60}
    GROUPS['won'][nm]=g_

# What the profiles say. Hand-entered players: position|left foot|cm if it matters|city
SELF='''Alan Shearer|Centre-Forward|||Newcastle upon Tyne
Robbie Fowler|Centre-Forward|left||Liverpool
Les Ferdinand|Centre-Forward|||London
Ian Wright|Centre-Forward|||London
Matt Le Tissier|Attacking Midfield|||
Emile Heskey|Centre-Forward|||
Eric Cantona|Centre-Forward|||
Dennis Bergkamp|Centre-Forward|||Amsterdam
Mark Viduka|Centre-Forward|||
Duncan Ferguson|Centre-Forward||193|
Ray Parlour|Midfield|||
Martin Keown|Centre-Back|||
David Seaman|Goalkeeper||193|
Gary McAllister|Midfield|||
Lee Dixon|Right-Back|||Manchester
Kenny Cunningham|Centre-Back|||Dublin
Chris Perry|Centre-Back|||London
Jason Dodd|Right-Back|||
Kevin Davies|Centre-Forward|||
Lee Bowyer|Midfield|||London
Nigel Martyn|Goalkeeper|||
Stephen Carr|Right-Back|||Dublin
Steve Watson|Right-Back|||
Nick Barmby|Attacking Midfield|||
Paul Telfer|Right-Back|||'''
own={hand[a[0]]:a[1:] for a in (l.split('|') for l in SELF.split('\n'))}
CITY={'Lisboa':'Lisbon','Newcastle upon Tyne':'Newcastle'}
CITIES={'London','Manchester','Liverpool','Birmingham','Dublin','Glasgow','Paris','Amsterdam','Madrid','São Paulo','Rio de Janeiro','Buenos Aires','Lisboa','Rotterdam','Leeds','Sheffield','Nottingham','Marseille','Barcelona','Montevideo','Lagos'}
facts={i:(str(a).split(' - ')[-1],b_,h_ if h_==h_ else 0,z) for i,a,b_,h_,z in pr[['player_id','position','foot','height','place_of_birth']].itertuples(index=False) if i in P}
facts.update(WFACT)
for i,(a,b_,h_,z) in own.items(): facts[i]=(a,b_,float(h_ or 0),z)
POS={'Goalkeeper':'goalkeepers','Centre-Back':'centre-backs','Left-Back':'left-backs','Right-Back':'right-backs','Defensive Midfield':'defensive midfielders','Attacking Midfield':'attacking midfielders','Centre-Forward':'strikers','Left Winger':'wingers','Right Winger':'wingers'}
for i,(a,b_,h_,z) in facts.items():
    A=lambda k,n: GROUPS[k].setdefault(n,set()).add(i)
    if a in POS: A('pos',POS[a])
    if a.endswith('Back'): A('pos','defenders')
    if b_=='left': A('pos','left-footed players')
    if h_>=193: A('pos','players 6ft 4in or taller')
    if 150<h_<=172: A('pos','players under 5ft 8in')
    if z in CITIES: A('city',CITY.get(z,z))
u=q[(q.c=='PL')].groupby('player_id').team_id.agg(set).to_dict()
for i in hand.values():
    if mine[i]: u[i]={t for t,_,_ in mine[i]}
for k in (4,5): GROUPS['many'][f'{k} or more Premier League clubs']={i for i,t in u.items() if len(t)>=k}

# Extra numbers. TABLES['y|PL'] = {player: yellow cards}, and so on
TABLES={}
def table(k,s): TABLES[k]={int(i):int(v) for i,v in s.items() if v>0 and i in P}
for c_ in ('PL','CH','LL','SA','BL','CL'):
    z=q[q.c==c_].groupby('player_id')
    for k,col in (('y','yellow_cards'),('u','subed_in'),('k','clean_sheets'),('p','penalty_goals')): table(f'{k}|{c_}',z[col].sum())
KNOWN={'y|PL':{'Lee Bowyer':99,'Kevin Davies':101},'k|PL':{'David Seaman':141,'Nigel Martyn':137},'p|PL':{'Alan Shearer':56}}
for k,v in KNOWN.items():
    for nm,x in v.items(): TABLES[k][hand[nm]]=x
for c_ in ('PL','LL','SA','BL'):
    for y in range(2012,2025):
        z=q[(q.c==c_)&(q.ys==y)].groupby('player_id');e=f'{y}/{(y+1)%100:02d}'
        table(f'g|{c_}|{e}',z.goals.sum())
        if c_=='PL': table(f'gs|{c_}|{e}',z.goals.sum()+z.assists.sum())
    z=q[(q.c==c_)&(q.ys>=2020)].groupby('player_id')
    for k,col in (('a','nb_on_pitch'),('g','goals'),('s','assists')): table(f'{k}|{c_}|since 2020',z[col].sum())
fee=pd.read_csv(D+'transfer_history.csv',usecols=['player_id','transfer_date','to_team_id','transfer_type','transfer_fee'])
fee['m']=pd.to_numeric(fee.transfer_fee,errors='coerce')/1e6
fee=fee[(fee.m>=1)&(fee.transfer_type=='Transfer')&(fee.transfer_date<'2025-06-01')&fee.player_id.isin(list(P))]
top=(fee.groupby('player_id').m.max()+.5).astype(int);table('f|',top)
GROUPS['cost']['€50 million or more']=set(top.index[top>=50]);GROUPS['cost']['€20 million or more']=set(top.index[top>=20])
for t,z in fee.groupby('to_team_id'):
    s=(z.groupby('player_id').m.max()+.5).astype(int).sort_values(ascending=False)
    if t in tn and len(s)>=40 and s.head(30).sum()>=600: table('f||'+tn[t],s)
print({k:len(v) for k,v in GROUPS.items()},len(TABLES),'tables')
