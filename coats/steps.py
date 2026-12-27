# Exact checks of each step of the induction, and of the missing exchange needed for 5+ piles.
import functools,itertools
from fractions import Fraction as F
exec(open('check.py').read().split("for p,N in((3,22)")[0])
srt=lambda q:tuple(sorted(q,reverse=True))
def Psi(f,h,base,T):   # best filling of the other piles with at least `base`, total T; full enumeration
    free=T-sum(base); n=len(base); best=None
    for cut in itertools.combinations(range(free+n-1),n-1):
        prev=-1;add=[]
        for x in cut+(free+n-1,): add.append(x-prev-1); prev=x
        v=f(srt([h]+[b+a for b,a in zip(base,add)])); best=v if best is None or v<best else best
    return best
# bulk inequalities, 4 piles, base (b,c,r)
bad1=bad2=n=0
for h in range(0,6):
  for b in range(1,5):
    for c in range(1,5):
      for r in range(0,5):
        for T in range(b+c+r,min(b+c+r+4,13-h)):
            n+=1
            P=lambda B,C:Psi(V,h,(B,C,r),T)
            bad1+=P(b,c)+P(b-1,c-1)<P(b-1,c)+P(b,c-1)
            if b+1+c-1+r<=T: bad2+=P(b-1,c)+P(b+1,c-1)<P(b,c-1)+P(b,c)
print("bulk steps, 4 piles: tested",n,"fails",bad1,bad2)
# four-pile exchange: x and x+i+j-k-l.  A pairs lower receiver with lower giver, B pairs lower receiver with higher giver
def four(p,N,f):
    n=no=fA=fB=0; exA=exB=None
    for m in range(2,N+1):
        for s in states(m,p):
            for i,j in itertools.combinations(range(p),2):
                for k,l in itertools.combinations([z for z in range(p) if z not in(i,j)],2):
                    if s[k]<1 or s[l]<1: continue
                    I,J=(i,j) if s[i]<=s[j] else (j,i); K,L=(k,l) if s[k]<=s[l] else (l,k)
                    mv=lambda u,d:srt([a+(z in u)-(z in d) for z,a in enumerate(s)])
                    lhs=f(srt(s))+f(mv((i,j),(k,l)))
                    A=f(mv((I,),(K,)))+f(mv((J,),(L,))); B=f(mv((I,),(L,)))+f(mv((J,),(K,)))
                    n+=1; no+=lhs<min(A,B)
                    if lhs<A: fA+=1; exA=exA or s
                    if lhs<B: fB+=1; exB=exB or s
    print(p,"piles to",N,"four-pile exchange tested",n,"fails",no,"| always A fails",fA,exA,"| always B fails",fB,exB)
four(4,13,V); four(4,22,G); four(5,17,G); four(6,14,G)
