"""Can n people clink in n - 1 full rounds when the outline has four or more corners? Asked of a SAT solver.

  python3 solver.py 10 four          no arrangement of 10 can (seconds)
  python3 solver.py 10 tri           with a triangle some can
  python3 solver.py 10 four f.cnf    writes the question out, for another solver and a proof checker

Needs python-sat. Point 0 is a corner and the others are numbered by angle around it. The conditions on
the signs of triples hold for every real arrangement, so UNSAT covers them all (and some unreal ones too).
"""
import sys,itertools,time
from pysat.solvers import Solver
from pysat.formula import IDPool
def build(n,mode):
    V=IDPool();cl=[]
    S=lambda i,j,k:V.id(('s',i,j,k))
    for j in range(1,n):
        for k in range(j+1,n): cl.append([S(0,j,k)])
    for a,b,c,d in itertools.combinations(range(n),4):
        q=[S(a,b,c),S(a,b,d),S(a,c,d),S(b,c,d)]
        for x,y,z in itertools.combinations(q,3): cl+= [[x,-y,z],[-x,y,-z]]
    col=lambda i,j,r:V.id(('c',min(i,j),max(i,j),r))
    R=range(1,n)
    for i,j in itertools.combinations(range(n),2):
        cl.append([col(i,j,r) for r in R])
        for r1,r2 in itertools.combinations(R,2): cl.append([-col(i,j,r1),-col(i,j,r2)])
    for i in range(n):
        for r in R:
            cl.append([col(i,j,r) for j in range(n) if j!=i])
            for j,k in itertools.combinations([x for x in range(n) if x!=i],2): cl.append([-col(i,j,r),-col(i,k,r)])
    for j in R: cl.append([col(0,j,j)])
    # crossings: ab x cd cross iff s(abc)!=s(abd) and s(cda)!=s(cdb)
    def sg(a,b,c):
        t=[a,b,c];p=1
        for i in range(3):
            for j in range(i+1,3):
                if t[i]>t[j]: p=-p
        return p*S(*sorted(t))
    for q in itertools.combinations(range(n),4):
        a,b,c,d=q
        for (p,q1),(r,t) in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            x1,x2,y1,y2=sg(p,q1,r),sg(p,q1,t),sg(r,t,p),sg(r,t,q1)
            X=V.id(('x',p,q1,r,t))
            for u in(1,-1):
                for w in(1,-1): cl.append([X,-u*x1,u*x2,-w*y1,w*y2])
            for k in R: cl.append([-X,-col(p,q1,k),-col(r,t,k)])
    if mode=='four': cl.append([S(1,j,n-1) for j in range(2,n-1)])
    else: cl+=[[-S(1,j,n-1)] for j in range(2,n-1)]
    return V,cl
if __name__=="__main__":
    n=int(sys.argv[1]);mode=sys.argv[2]
    V,cl=build(n,mode);t=time.time()
    if len(sys.argv)>3:
        with open(sys.argv[3],"w") as f:
            print("p cnf",V.top,len(cl),file=f)
            for c in cl: print(*c,0,file=f)
        sys.exit()
    with Solver(name='cadical195',bootstrap_with=cl) as s:
        print(n,mode,'vars',V.top,'clauses',len(cl),flush=True);print(n,mode,'SAT' if s.solve() else 'UNSAT',round(time.time()-t,1),'s',flush=True)
