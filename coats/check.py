# 1. brute-force simulation of real coats (not sizes), to check the size-only model. 2. is "even out the other piles" always best?
import random,functools,itertools
from fractions import Fraction as F
def spread(q,i,d):               # water-fill: each lifted coat onto the smallest other pile
    q=list(q)
    for _ in range(d):
        j=min((k for k in range(len(q)) if k!=i),key=lambda k:q[k]); q[j]+=1
    return tuple(sorted(q,reverse=True))
@functools.lru_cache(None)
def G(s):
    m=sum(s)
    if m==0:return F(0)
    return sum(d+G(spread(s[:i]+(s[i]-1-d,)+s[i+1:],i,d)) for i in range(len(s)) for d in range(s[i]))/F(m)
@functools.lru_cache(None)
def V(s):
    m=sum(s)
    if m==0:return F(0)
    t=F(0)
    for i in range(len(s)):
        o=[k for k in range(len(s)) if k!=i]
        for d in range(s[i]):
            b=None
            for sp in itertools.product(range(d+1),repeat=len(o)-1):
                if sum(sp)>d: continue
                q=list(s);q[i]-=1+d
                for k,e in zip(o,sp+(d-sum(sp),)): q[k]+=e
                v=V(tuple(sorted(q,reverse=True))); b=v if b is None or v<b else b
            t+=d+b
    return t/m
def states(m,p,mx=None):
    mx=m if mx is None else mx
    if p==1:
        if m<=mx: yield (m,)
        return
    for a in range(min(m,mx),-1,-1):
        for r in states(m-a,p-1,a): yield (a,)+r
for p,N in((3,22),(4,13)):
    bad=[(s,float(G(s)-V(s))) for m in range(N+1) for s in states(m,p) if G(s)!=V(s)]
    print(p,"piles, up to",N,"coats: states where evening out is not optimal:",len(bad),bad[:5])
    # 1-Lipschitz claim
    w=max(abs(V(s)-V(tuple(sorted([*(a+(k==i)-(k==j) for k,a in enumerate(s))],reverse=True)))) for m in range(1,N+1) for s in states(m,p) for i in range(p) for j in range(p) if i!=j and s[j]>0)
    print("  largest change from moving one coat",float(w))
random.seed(1)
def sim(n,p,tidy=False):
    P=[list(range(n))]+[[] for _ in range(p-1)]; L=0; o=list(range(n)); random.shuffle(o)
    for c in o:
        i=next(k for k in range(p) if c in P[k]); up=[]
        while P[i][-1]!=c: up.append(P[i].pop()); L+=1; 
        P[i].pop()
        if tidy: P[i]+=up[::-1]
        else:
            for x in up: j=min((k for k in range(p) if k!=i),key=lambda k:len(P[k])); P[j].append(x)
    return L
T=20000
for n,p,t in((40,1,True),(40,2,False),(40,3,False),(20,4,False)): print("simulated",n,p,sum(sim(n,p,t) for _ in range(T))/T)
