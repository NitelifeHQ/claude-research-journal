# Independent check: exact rational arithmetic, no code shared with the search.
import json,sys
from fractions import Fraction as F
def meet(p,q,r,s):
    "do closed segments pq and rs share a point? solve p+t(q-p)=r+u(s-r)"
    a,b=q[0]-p[0],q[1]-p[1];c,d=s[0]-r[0],s[1]-r[1];D=a*d-b*c
    x,y=r[0]-p[0],r[1]-p[1]
    if D==0: return x*b-y*a==0 and max(min(p[0],q[0]),min(r[0],s[0]))<=min(max(p[0],q[0]),max(r[0],s[0]))
    t,u=F(x*d-y*c,D),F(x*b-y*a,D)
    return 0<=t<=1 and 0<=u<=1
def check(P,R):
    n=len(P);seen=set()
    assert len(set(map(tuple,P)))==n and len(R)==n-1
    for r in R:
        assert sorted(v for e in r for v in e)==list(range(n))
        for i,e in enumerate(r):
            k=frozenset(e);assert k not in seen;seen.add(k)
            for f in r[:i]: assert not meet(P[e[0]],P[e[1]],P[f[0]],P[f[1]])
    assert len(seen)==n*(n-1)//2
if __name__=='__main__':
    for n,d in sorted(json.load(open(sys.argv[1])).items(),key=lambda x:int(x[0])):
        check(d['points'],d['rounds']);print(n,'people,',int(n)-1,'rounds: correct')
    # planted fault must be caught
    d=json.load(open(sys.argv[1]))['8'];a,b=d['rounds'][0][:2];d['rounds'][0][:2]=[[a[0],b[0]],[a[1],b[1]]]
    try: check(d['points'],d['rounds']);print('PLANTED FAULT MISSED')
    except AssertionError: print('planted fault caught')
