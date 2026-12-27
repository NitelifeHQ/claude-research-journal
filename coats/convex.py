# Exact (fractions) tests of the convexity properties used in the proof.
import functools,sys
from fractions import Fraction as F
exec(open('check.py').read().split("for p,N in((3,22)")[0])   # spread, G, V, states
srt=lambda q:tuple(sorted(q,reverse=True))
def test(p,N,f):
    C=C2=C2m=X=n=0; ex={}
    for m in range(2,N+1):
        for s in states(m,p):
            for i in range(p):
                for k in range(p):
                    for l in range(k,p):
                        if i in(k,l): continue
                        q=list(s);q[i]+=2;q[k]-=1;q[l]-=1
                        if min(q)>=0:
                            a=list(s);a[i]+=1;a[k]-=1;b=list(s);b[i]+=1;b[l]-=1; n+=1
                            if f(s)+f(srt(q))<f(srt(a))+f(srt(b)): 
                                if k==l:C+=1
                                else: C2+=1; ex.setdefault('C2',(s,i,k,l))
                        q=list(s);q[i]-=2;q[k]+=1;q[l]+=1
                        if min(q)>=0:
                            a=list(s);a[i]-=1;a[k]+=1;b=list(s);b[i]-=1;b[l]+=1
                            if f(s)+f(srt(q))<f(srt(a))+f(srt(b)) and k!=l: C2m+=1; ex.setdefault('C2m',(s,i,k,l))
    print(p,"piles to",N,"tested",n,"fails: straight",C,"| two-from",C2,"| two-to",C2m,ex)
test(3,22,V); test(4,13,V); test(4,20,G); test(5,16,G)
# direct check of the forced-height function being convex (p=3,4,5) with G
def Phi(h,c,R,T):
    q=[c]+list(R)
    for _ in range(T-c): j=min(range(len(q)),key=lambda k:q[k]); q[j]+=1
    return G(srt(q+[h]))
bad=n=0
for p in(3,4,5):
    for M in range(1,{3:20,4:16,5:14}[p]):
        for s in states(M,p-1):
            h=s[0]
            for hh in set(s):
                R=list(s);R.remove(hh)
                for T in range(2,9):
                    for c in range(1,T):
                        n+=1; bad+= Phi(hh,c-1,R,T)+Phi(hh,c+1,R,T)<2*Phi(hh,c,R,T)
print("forced height convex: tested",n,"fails",bad)
# In the published note the two-from and two-to tests are recognised as one inequality, called E; both are kept here as they were run.
