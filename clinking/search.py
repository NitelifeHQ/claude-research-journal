"""Look for places to stand so that n people need only n-1 rounds.
Guests stand on three slightly bent lines. Needs ortools (pip install ortools).
Writes found.json; check it with: python3 verify.py found.json"""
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

import math,random,sys,time,json
from ortools.sat.python import cp_model
from itertools import combinations
def arms(sizes,centre,c=.02):
    P=[(0,0)] if centre else [];V=[(0,0)] if centre else []
    K=max(sizes)
    for a,s in enumerate(sizes):
        for j in range(1,s+1):
            r=(j+.13*a)/(K+1);t=2*math.pi*a/3+c*(1-r)
            P.append((round(1e9*r*math.cos(t)),round(1e9*r*math.sin(t))));V.append((a,j))
    return P,V
def symarms(k,centre,c=.02):
    P=[(0,0)] if centre else []
    for j in range(1,k+1):
        for a in range(3):
            r=j/k;t=2*math.pi*a/3+c*(1-r);P.append((round(1e9*r*math.cos(t)),round(1e9*r*math.sin(t))))
    return P
def matchings(P,orbit=None,cap=10**6,rng=None,tl=60):
    n=len(P);E=list(combinations(range(n),2));ix={e:i for i,e in enumerate(E)};X=[0]*len(E)
    for i in range(len(E)):
        for j in range(i):
            if cross(P,E[i],E[j]) or (orbit and orbit[i]==orbit[j]):X[i]|=1<<j;X[j]|=1<<i
    out=[];seen=set();t=time.time()
    def rec(left,bad,cur):
        if not left: out.append(cur);return
        a=left[0];L=left[1:]
        for b in L:
            i=ix[a,b]
            if not bad>>i&1: rec([v for v in L if v!=b],bad|X[i],cur+[i])
            if len(out)>=cap or time.time()-t>tl:return
    def one(left,bad,cur):   # random greedy with small backtracking
        if not left: return cur
        a=left[0];L=left[1:];q=L[:];rng.shuffle(q)
        for b in q[:3]:
            i=ix[a,b]
            if not bad>>i&1:
                r=one([v for v in L if v!=b],bad|X[i],cur+[i])
                if r:return r
    if rng is None: rec(list(range(n)),0,[])
    else:
        while time.time()-t<tl and len(out)<cap:
            r=one(list(range(n)),0,[])
            if r:
                f=frozenset(orbit[i] for i in r) if orbit else frozenset(r)
                if f not in seen: seen.add(f);out.append(r)
    return E,out
def cover(U,sets,tl,w=2):
    m=cp_model.CpModel();x=[m.NewBoolVar('') for _ in sets];by=[[] for _ in range(U)]
    for v,s in zip(x,sets):
        for u in s:by[u].append(v)
    if any(not b for b in by): return 'uncovered'
    for b in by:m.AddExactlyOne(b)
    s=cp_model.CpSolver();s.parameters.max_time_in_seconds=tl;s.parameters.num_workers=w
    r=s.Solve(m);return [i for i,v in enumerate(x) if s.Value(v)] if r in(2,4) else s.StatusName(r)
def orbits(P,centre):
    n=len(P);o=int(centre);rot=lambda v:v if v<o else o+3*((v-o)//3)+((v-o)%3+1)%3
    E=list(combinations(range(n),2));d={};k=0
    for e in E:
        if e in d:continue
        f=e
        for _ in range(3):d[f]=k;f=tuple(sorted((rot(f[0]),rot(f[1]))))
        k+=1
    return [d[e] for e in E],k,rot
def symsolve(k,centre,cap,tl,seed=None):
    P=symarms(k,centre);assert genpos(P);orb,K,rot=orbits(P,centre)
    E,M=matchings(P,orb,cap,random.Random(seed) if seed is not None else None,tl/3)
    d={}
    for m in M:d.setdefault(frozenset(orb[i] for i in m),m)
    S=list(d);full=[]
    if not centre: # rounds that are unchanged by a third of a turn
        ix={e:i for i,e in enumerate(E)};R=[[] for _ in range(K)]
        for i,e in enumerate(E):R[orb[i]].append(e)
        good=[c for c in range(K) if len({v for e in R[c] for v in e})==6 and not any(cross(P,a,b) for a,b in combinations(R[c],2))]
        def rec(st,used,cur):
            if len(used)==len(P):full.append(cur);return
            for q in range(st,len(good)):
                c=good[q];vs={v for e in R[c] for v in e}
                if vs&used or any(cross(P,a,b) for x in cur for a in R[x] for b in R[c]):continue
                rec(q+1,used|vs,cur+[c])
        rec(0,set(),[])
    r=cover(K,S+[frozenset(f) for f in full],tl)
    if not isinstance(r,list):return P,(len(S),len(full),r)
    out=[]
    for i in r:
        if i<len(S):
            m=[E[j] for j in d[S[i]]]
            for _ in range(3):out.append(m);m=[tuple(sorted((rot(a),rot(b)))) for a,b in m]
        else:out.append([e for c in full[i-len(S)] for e in R[c]])
    return P,out
def full(sizes,centre,tl):
    P,_=arms(sizes,centre);assert genpos(P)
    E,M=matchings(P,None,60000,None,60);r=cover(len(E),M,tl)
    return P,([[E[j] for j in M[i]] for i in r] if isinstance(r,list) else (len(M),r))
if __name__=='__main__':
    res={}
    def rep(n,P,o):
        ok=isinstance(o,list);print(n,'hull',hull(P),'FOUND' if ok else o,flush=True)
        if ok:res[n]={'points':P,'rounds':o};json.dump(res,open('found.json','w'))
    rep(8,*full((3,2,2),1,60));rep(8,*full((3,3,2),0,60)) if 8 not in res else 0
    for k,c in((2,0),(3,1),(4,0),(5,1)):rep(3*k+c,*symsolve(k,c,10**6,60))
    rep(14,*full((5,4,4),1,120))
    if 14 not in res:rep(14,*full((5,5,4),0,60))
    rep(18,*symsolve(6,0,150000,90,1));rep(22,*symsolve(7,1,150000,120,1))
