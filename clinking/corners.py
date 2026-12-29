"""Can a stand with four or more corners on its outline work? Usage: corners.py N SECONDS
The linear program is a weaker demand than a real solution, so a gap above 0 rules a stand out.
Needs numpy and scipy."""
import itertools,random,sys,math
def ori(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def cross(P,e,f):
    a,b=e;c,d=f
    if len({a,b,c,d})<4: return False
    A,B,C,D=P[a],P[b],P[c],P[d]
    return (ori(A,B,C)>0)!=(ori(A,B,D)>0) and (ori(C,D,A)>0)!=(ori(C,D,B)>0)
def genpos(P): return all(ori(*t)!=0 for t in itertools.combinations(P,3))
def hull(P):
    n=len(P);h=set()
    for i in range(n):
        for j in range(n):
            if i!=j and all(ori(P[i],P[j],P[k])>0 for k in range(n) if k not in(i,j)): h|={i,j}
    return len(h)
def setup(P):
    n=len(P);E=list(itertools.combinations(range(n),2));ix={e:i for i,e in enumerate(E)}
    X=[[cross(P,e,f) for f in E] for e in E]
    M=[]
    def rec(left,cur):
        if not left: M.append(tuple(cur));return
        a=left[0]
        for b in left[1:]:
            i=ix[a,b]
            if all(not X[i][j] for j in cur): rec([v for v in left if v not in(a,b)],cur+[i])
    rec(list(range(n)),[])
    return E,X,M
def factor(P,limit=200000):
    "partition of all pairs into n-1 noncrossing perfect matchings; None=proved impossible, 'gave up' if limit hit"
    E,X,M=setup(P);by=[[] for _ in E]
    for m in M:
        s=sum(1<<i for i in m)
        for i in m: by[i].append((s,m))
    if any(not b for b in by): return None
    cnt=[0]
    def rec(used,sol):
        if used==(1<<len(E))-1: return sol
        cnt[0]+=1
        if cnt[0]>limit: return 'gave up'
        best=None
        for i in range(len(E)):
            if used>>i&1: continue
            o=[t for t in by[i] if not t[0]&used]
            if best is None or len(o)<len(best): best=o
            if not o: return None
        for s,m in best:
            r=rec(used|s,sol+[m])
            if r is not None: return r
        return None
    r=rec(0,[])
    return r if r in(None,'gave up') else [[E[i] for i in m] for m in r]

import random,sys,time,numpy as np
from scipy.optimize import linprog
from collections import Counter
def frac(P):
    E,X,M=setup(P);A=np.zeros((len(E),len(M)))
    for j,m in enumerate(M):
        for i in m:A[i,j]=1
    if (A.sum(1)==0).any(): return None
    # max t: weights w>=.. find dual: maximise sum w - with w(M)<=0, |w|<=1
    r=linprog(-np.ones(len(E)),A_ub=A.T,b_ub=np.zeros(len(M)),bounds=[(-1,1)]*len(E),method='highs')
    return -r.fun,E,r.x

import random,sys,time
from collections import Counter
def climb(rng,n,want,T):
    "hill-climb on dead edges then on the LP gap; want(h) = allowed hull"
    t=time.time();c=Counter();best=99
    while time.time()-t<T:
        P=[(rng.randrange(10**6),rng.randrange(10**6)) for _ in range(n)]
        if not genpos(P) or not want(hull(P)):continue
        def sc(P):
            r=frac(P)
            if r is None:
                E,X,M=setup(P);s=set()
                for m in M:s|=set(m)
                return 1000+len(E)-len(s)
            return r[0]
        v=sc(P);stale=0
        while v>1e-7 and stale<120 and time.time()-t<T:
            Q=P[:];i=rng.randrange(n);s=rng.choice([1e4,5e4,2e5]);Q[i]=(round(Q[i][0]+rng.gauss(0,s)),round(Q[i][1]+rng.gauss(0,s)))
            if not genpos(Q) or not want(hull(Q)):continue
            w=sc(Q);stale=0 if w<v-1e-9 else stale+1
            if w<=v:P,v=Q,w
        c['reached 0' if v<=1e-7 else 'stuck']+=1;best=min(best,v)
        if v<=1e-7 and want(4):print('!!!',P)
    return dict(c),round(best,3)
n=int(sys.argv[1]);T=float(sys.argv[2])
print(n,'triangle',climb(random.Random(1),n,lambda h:h==3,T/3),flush=True)
print(n,'four or more',climb(random.Random(2),n,lambda h:h>=4,2*T/3),flush=True)
