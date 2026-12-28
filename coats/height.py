# Height limit H. V is the TRUE optimum over every feasible placement, in exact fractions.
# Checks: (1) lowest-first attains it, (2) two states one coat apart differ by at most 1,
# (3) inequality (E). Sizes run over 0..H with total at most (p-1)H+1, where a dig is always possible.
import functools,itertools,sys
from fractions import Fraction as F
sys.setrecursionlimit(10000)
srt=lambda t:tuple(sorted(t,reverse=True))
def states(m,n,mx):
    if n==0:
        if m==0: yield ()
        return
    for a in range(min(m,mx),-1,-1):
        for r in states(m-a,n-1,a): yield (a,)+r
def places(b,r,H):
    if len(b)==1:
        if b[0]+r<=H: yield (b[0]+r,)
        return
    for a in range(min(r,H-b[0])+1):
        for t in places(b[1:],r-a,H): yield (b[0]+a,)+t
def level(b,r,H):
    b=list(b)
    for _ in range(r):
        i=min(range(len(b)),key=b.__getitem__); assert b[i]<H; b[i]+=1
    return tuple(b)
def run(p,H):
    @functools.lru_cache(None)
    def V(x):
        m=sum(x)
        if m==0: return F(0)
        s=F(0)
        for i in range(p):
            o=x[:i]+x[i+1:]
            for h in range(x[i]):
                d=x[i]-1-h
                best=min(V(srt(q+(h,))) for q in places(o,d,H))
                bad[0]+=V(srt(level(o,d,H)+(h,)))!=best; n[0]+=1
                s+=d+best
        return s/m
    bad=[0,0,0];n=[0,0,0]
    for m in range(1,(p-1)*H+2):
        for x in states(m,p,H):
            V(x)
            for i in range(p):
                for k in range(p):
                    if i==k or x[k]<1 or x[i]>=H: continue
                    y=list(x);y[i]+=1;y[k]-=1; n[1]+=1; bad[1]+=abs(V(x)-V(srt(y)))>1
                    for l in range(k,p):
                        if l==i: continue
                        z=list(y);z[i]+=1;z[l]-=1
                        if z[i]>H or z[l]<0: continue
                        w=list(x);w[i]+=1;w[l]-=1
                        n[2]+=1; bad[2]+=V(x)+V(srt(z))<V(srt(y))+V(srt(w))
    print(f"{p} piles, limit {H}, up to {(p-1)*H+1} coats: lowest-first {n[0]} digs {bad[0]} fail | one coat apart {n[1]} pairs {bad[1]} fail | E {n[2]} cases {bad[2]} fail",flush=True)
for p,H in((3,2),(3,3),(3,4),(3,5),(3,6),(3,8),(4,2),(4,3),(4,4),(4,5),(4,6),(5,2),(5,3),(5,4),(6,3)): run(p,H)
