"""Does a river below a power dam keep holidays?  Usage: python3 river_calendar.py
Downloads public USGS flow data on the first run (about 25 files), then prints every table used in README.md.
Provisional data can be revised, so recent figures may shift a little."""
import datetime as D,math,random,statistics as S,os,glob,urllib.request
B='https://%swaterservices.usgs.gov/nwis/%s/?format=rdb&parameterCd=00060&sites=%s&startDT=%s&endDT=%s'
def get(path,*a):
    if not os.path.exists(path): urllib.request.urlretrieve(B%a,path)
SITES=('01578310','01576000','01463500','02080500','02334430','02169000')
os.makedirs('iv',exist_ok=True)
for _s in SITES: get(f'dv_{_s}.txt','','dv',_s,'1967-10-01','2026-12-25&statCd=00003')
for _y in range(2007,2027): get(f'iv/{_y}.txt','nwis.','iv','01578310',f'{_y}-11-15',f'{_y}-12-31')
CAP=80000  # leave out storm periods: 15-day mean at Marietta above this, cubic feet per second
def load(s):
    q={}
    for l in open(f'dv_{s}.txt'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='USGS' and len(p)>3:
            try: q[D.date.fromisoformat(p[2])]=float(p[3])
            except ValueError: pass
    return q
Q={s:load(s) for s in('01578310','01576000','01463500')}
day=D.timedelta(1)
def win(q,d,ex=True): 
    w=[q.get(d+k*day) for k in range(-7,8) if k or not ex]
    return None if any(v is None or v<=0 for v in w) else w
def anom(q,d):
    w=win(q,d); 
    return None if w is None or q.get(d,0)<=0 else math.log(q[d])-S.mean(map(math.log,w))
def ok(d):
    w=win(Q['01576000'],d,False); return w is not None and S.mean(w)<=CAP
def thanks(y):
    d=D.date(y,11,1); d+=((3-d.weekday())%7)*day; return d+21*day
def hol(d):
    t=thanks(d.year)
    return (d.month,d.day) in{(12,24),(12,25),(12,26),(12,31),(1,1),(1,2)} or d in(t,t+day)
def season(y):
    d=D.date(y,11,15)
    while d<=D.date(y+1,2,15): yield d; d+=day
pc=lambda x:f'{100*(math.exp(x)-1):+.0f}%'
def run(s,y0,y1,mm=(12,25)):
    q=Q[s];C=[];pool={};wk=[[]for _ in range(7)]
    for y in range(y0,y1+1):
        o=[]
        for d in season(y):
            if hol(d) or not ok(d): continue
            a=anom(q,d)
            if a is None: continue
            wk[d.weekday()].append(a)
            if d.weekday()<5:o.append(a)
        yy=y+1 if mm[0]==1 else y
        c=D.date(yy,*mm)
        if c.weekday()<5 and ok(c) and anom(q,c) is not None and o: C.append((c,anom(q,c))); pool[c]=o
    m=S.mean(a for _,a in C);R=random.Random(1)
    n=20000;k=sum(S.mean(R.choice(pool[c]) for c,_ in C)<=m for _ in range(n))
    W=[S.mean(x) for x in wk]
    print(s,y0,y1,mm,'n',len(C),'mean',pc(m),'median',pc(S.median(a for _,a in C)),'p',(k+1)/(n+1),'| Mon..Sun',*map(pc,W))
    return C,wk
print('\n===== 1. Planned test: weekday Christmases, 15-day window')
for s in Q: C,_=run(s,1967,2025); 
for a,b in((1967,1989),(1990,2009),(2010,2025)): run('01578310',a,b)
run('01578310',1967,2025,(1,1))
C,_=run('01578310',1967,2025)
print([(str(c),c.strftime('%a'),pc(a),int(Q['01578310'][c])) for c,a in C])
print('\n===== 2. Storm-corrected, with every calendar date as a placebo')
c,m=Q['01578310'],Q['01576000']
# storm-corrected: ln(Conowingo) minus ln(mean of Marietta same day and day before), then same 15-day window contrast
def r(d):
    a,b,e=c.get(d,0),m.get(d,0),m.get(d-day,0)
    return math.log(a)-math.log((b+e)/2) if a>0 and b>0 and e>0 else None
def an(d,skiphol=False):
    if not ok(d) or r(d) is None: return None
    w=[r(d+k*day) for k in range(-7,8) if k]
    return None if None in w else r(d)-S.mean(w)
A={}
d=D.date(1967,10,20)
while d<D.date(2026,12,10):
    A[d]=an(d); d+=day
def summ(ds): 
    v=[A[d] for d in ds if A.get(d) is not None]
    return (len(v),pc(S.mean(v)),pc(S.median(v))) if v else None
for lab,y0,y1 in(('all',1967,2025),('67-89',1967,1989),('90-09',1990,2009),('10-25',2010,2025)):
    ys=range(y0,y1+1)
    print(lab,'Xmas weekday',summ([D.date(y,12,25) for y in ys if D.date(y,12,25).weekday()<5]),
     'Xmas weekend',summ([D.date(y,12,25) for y in ys if D.date(y,12,25).weekday()>4]),
     'NewYear wkdy',summ([D.date(y+1,1,1) for y in ys if D.date(y+1,1,1).weekday()<5]),
     'Thanksg',summ([thanks(y) for y in ys]),
     '| winter wkday',summ([x for y in ys for x in season(y) if x.weekday()<5 and not hol(x)]),
     'Sat',summ([x for y in ys for x in season(y) if x.weekday()==5 and not hol(x)]),'Sun',summ([x for y in ys for x in season(y) if x.weekday()==6 and not hol(x)]))
# placebo: every calendar date, weekdays only
def rank(y0,y1):
    T={}
    for x,a in A.items():
        if a is not None and x.weekday()<5 and y0<=x.year<=y1: T.setdefault((x.month,x.day),[]).append(a)
    L=sorted((S.mean(v),k,len(v)) for k,v in T.items() if len(v)>=5)
    print(y0,y1,len(L),'lowest',[(k,pc(a),n) for a,k,n in L[:8]])
    for q in((12,25),(1,1),(7,4),(12,24),(12,26)): 
        i=[j for j,z in enumerate(L) if z[1]==q]; print('   ',q,'rank',i and i[0]+1,i and pc(L[i[0]][0]))
rank(1967,2025);rank(1967,1989);rank(1990,2009);rank(2010,2025)
# per-winter permutation on corrected values
R=random.Random(2)
for y0,y1 in((1967,2025),(1967,2009),(2010,2025)):
    C=[];P=[]
    for y in range(y0,y1+1):
        x=D.date(y,12,25)
        if x.weekday()<5 and A[x] is not None:
            C.append(A[x]);P.append([A[z] for z in season(y) if z.weekday()<5 and not hol(z) and A.get(z) is not None])
    n=50000;k=sum(S.mean(R.choice(p) for p in P)<=S.mean(C) for _ in range(n)); 
    print('corrected',y0,y1,len(C),pc(S.mean(C)),'p',(k+1)/(n+1))
for w,n in((lambda y:(lambda f:f+((7-f.weekday())%7)*day)(D.date(y,9,1)),'Labor'),(lambda y:D.date(y,5,31)-D.date(y,5,31).weekday()*day,'Memorial')):
    print(n,summ([w(y) for y in range(1968,2026)]))
# weekend dip by decade
for y in range(1967,2026,10):
    s=[(x.weekday(),a) for x,a in A.items() if a is not None and y<=x.year<y+10 and not hol(x)]
    print(y,'Sun vs weekdays',pc(S.mean(a for w,a in s if w==6)-S.mean(a for w,a in s if w<5)))
print('Dec25 daily max since 1967 at gauge',sorted(((int(c.get(D.date(y,12,25),0)),y) for y in range(1967,2026)),reverse=True)[:6])
print('\n===== 3. Three more dammed rivers, ranked by median')
def rk(q,y0,y1,lab):
    T={}
    for d in q:
        if d.weekday()<5 and y0<=d.year<=y1:
            a=anom(q,d)
            if a is not None:T.setdefault((d.month,d.day),[]).append(a)
    L=sorted((S.median(v),k,len(v)) for k,v in T.items() if len(v)>=5 and k!=(2,29))
    pos={k:(i+1,pc(a)) for i,(a,k,_) in enumerate(L)}
    print(lab,y0,y1,'dates',len(L),'| low5',[(k,pc(a)) for a,k,_ in L[:5]],'|',{k:pos.get(k) for k in((12,25),(1,1),(7,4),(11,11),(12,26),(12,24))})
for s in('01578310','01576000','01463500','02080500','02334430','02169000'):
    q=load(s); print(s,len(q),min(q),max(q))
    for a,b in((1967,2025),(1967,1995),(1996,2025)): rk(q,a,b,s)
print('\n===== 4. Christmas Day by the hour, thousands of cubic feet per second; then December 18 to 25, 2026')
V={}
for f in glob.glob('iv/*.txt'):
    for l in open(f):
        p=l.split('\t')
        if p[0]=='USGS':
            try:V.setdefault(p[2][:10],{}).setdefault(int(p[2][11:13]),[]).append(float(p[4]))
            except ValueError:pass
def h(d): 
    x=V.get(str(d),{}); return [S.mean(x[i])/1000 for i in range(24)] if len(x)==24 else None
for y in range(2007,2026):
    x=h(D.date(y,12,25)); print(y,D.date(y,12,25).strftime('%a'),x and ' '.join(f'{v:.0f}' for v in x))
for d in range(18,26): 
    x=V.get(f'2026-12-{d}'); a=[S.mean(v) for v in x.values()]; print(d,len(x),round(S.mean(a)),round(min(min(v) for v in x.values())),round(max(max(v) for v in x.values())))
print('\n===== 5. New Year')
print('---- NEW YEAR base rate: storm-corrected flow on Jan 1 vs mean of the weekdays among Dec 27-31')
for a,b in((1968,1995),(1996,2009),(2010,2026)):
    H=[]
    for y in range(a,b+1):
        x=D.date(y,1,1)
        if x.weekday()>4 or r(x) is None: continue
        w=[r(x-k*day) for k in range(1,6) if (x-k*day).weekday()<5]
        if None in w: continue
        H.append((y,r(x)<S.mean(w),round(100*(math.exp(r(x)-S.mean(w))-1))))
    print(a,b,sum(h for _,h,_ in H),'of',len(H),H if a>2000 else '')
print('\n===== 6. Sundays')
print('---- SUNDAYS by year: storm-corrected Sunday minus Mon-Fri, all seasons, holidays out')
def gap(xs):
    s=[a for x,a in xs if x.weekday()==6]; w=[a for x,a in xs if x.weekday()<5]
    return (pc(S.mean(s)-S.mean(w)),pc(S.median(s)-S.median(w)),len(s)) if len(s)>5 else None
I=[(x,a) for x,a in A.items() if a is not None and not hol(x)]
for y in range(2005,2027): print(y,gap([z for z in I if z[0].year==y]))
print('2010-18',gap([z for z in I if 2010<=z[0].year<=2018]),'2019-26',gap([z for z in I if z[0].year>=2019]))
print('winter only 2010-18',gap([z for z in I if 2010<=z[0].year<=2018 and z[0].month in(11,12,1,2)]),'2019-26',gap([z for z in I if z[0].year>=2019 and z[0].month in(11,12,1,2)]))
