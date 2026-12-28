# Club teammates of well-known players, run by build.py. Two players count if both played for the club
# that season and their stays overlapped by two weeks or more. Internationals are not covered.
STARS='''Emile Heskey,Peter Crouch,Robbie Keane,Michael Owen,Nicolas Anelka,Craig Bellamy,Jermain Defoe,Steven Gerrard,Frank Lampard,Wayne Rooney,Cristiano Ronaldo,Lionel Messi,Zlatan Ibrahimović,Thierry Henry,Didier Drogba,Jamie Vardy,Harry Kane,Mohamed Salah,James Milner,Ashley Young,Joe Cole,Rio Ferdinand,John Terry,David Beckham,Paul Scholes,Ryan Giggs,Jamie Carragher,Fernando Torres,Luis Suárez,Mario Balotelli,Carlos Tevez,Dimitar Berbatov,Darren Bent,Andy Carroll,Kevin Nolan,Jay-Jay Okocha,Louis Saha,Tim Cahill,Tim Howard,Mikel Arteta,Cesc Fàbregas,Robin van Persie,Theo Walcott,Aaron Lennon,Gareth Bale,Luka Modrić,Kyle Walker,Joe Hart,Shaun Wright-Phillips,Scott Parker,Gareth Barry,Stewart Downing,Mark Noble,Jack Grealish,Danny Ings,Danny Welbeck,Daniel Sturridge,Raheem Sterling,Jordan Henderson,Eden Hazard,Sergio Agüero,Vincent Kompany,Kevin De Bruyne,Virgil van Dijk,Christian Eriksen,Marouane Fellaini,Romelu Lukaku,Olivier Giroud,Mesut Özil,Alexis Sánchez,Paul Pogba,Edinson Cavani,Neymar,Kylian Mbappé,Karim Benzema,Sergio Ramos,Andrea Pirlo,Ronaldinho,Andriy Shevchenko,Hernán Crespo,Robert Lewandowski,Antoine Griezmann,Dirk Kuyt,Xabi Alonso,Javier Mascherano,Charlie Adam,Grant Holt,Rickie Lambert,Troy Deeney,Glenn Murray,Callum Wilson,Chris Wood,Bukayo Saka,Marcus Rashford,Harry Maguire,Phil Jones,Jonjo Shelvey,Demba Ba,Harry Kewell,Mark Viduka,Shay Given,Jussi Jääskeläinen,David James,Brad Friedel,Kevin Phillips,Bobby Zamora,Clint Dempsey,Damien Duff,Danny Murphy,Jack Wilshere,Wilfried Zaha,Christian Benteke,Gabriel Agbonlahor,Ross Barkley,Dele Alli,Jesse Lingard,Roy Keane,Patrick Vieira,Dwight Yorke,Sol Campbell,Ruud van Nistelrooy,Edgar Davids,Emmanuel Adebayor,William Gallas,Ashley Cole,Glen Johnson,Pepe Reina,Alan Shearer'''.split(',')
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
MATES={}
for nm in STARS:
    i=hand.get(nm) or find(nm);assert i and mine[i],nm
    MATES[P[i]['nm']]={j for t,lo,hi in mine[i] for j,x,y in team[t] if j!=i and min(hi,y)-max(lo,x)>=14}
