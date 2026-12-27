"""Independent check: for each tablet try every way of giving digits to the signs, by brute force.
Counts every reading in which the tablet is either faultless or has exactly one wrong sign.
Written separately from the generator, and it tries each possible one-sign repair directly."""
from itertools import permutations
T={'I':"52 50 102/11 10 21/63 60 123",
'II':"21 23 44/10 49 59/61 20 80/91 92 183",
'III':"31 55 86/39 58 96/69 113 182",
'IV':"21 26 25 72/8 52 26 86/38 50 22 110/67 128 73 268",
'V':"8 38 56 112/13 53 55 121/29 53 50 132/50 144 161 355"}
def bad(g):
    R,C=len(g),len(g[0])
    r=[i for i in range(R) if sum(g[i][:-1])!=g[i][-1]]
    c=[j for j in range(C) if sum(g[i][j] for i in range(R-1))!=g[-1][j]]
    return r,c
def letters(t):
    ids={};out=''
    for ch in t:
        out+= ids.setdefault(ch,chr(65+len(ids))) if ch.isdigit() else ch
    return out,ids
if __name__=='__main__':
  for name,t in T.items():
    enc,ids=letters(t);k=len(ids);cells=[r.split() for r in enc.split('/')]
    lead={w[0] for r in cells for w in r if len(w)>1};L='ABCDEFGHIJ'[:k];found=[]
    for p in permutations(range(10),k):
        m=dict(zip(L,p))
        if any(m[x]==0 for x in lead): continue
        g=[[0]*len(r) for r in cells]
        for i,r in enumerate(cells):
            for j,w in enumerate(r):
                v=0
                for ch in w: v=v*10+m[ch]
                g[i][j]=v
        r,c=bad(g)
        if not r and not c: found.append((m,'faultless'));continue
        if len(r)!=1 or len(c)!=1: continue
        i,j=r[0],c[0];s=str(g[i][j])
        for q in range(len(s)):
            for d in '0123456789':
                if d==s[q] or (q==0 and len(s)>1 and d=='0'): continue
                g[i][j]=int(s[:q]+d+s[q+1:])
                if bad(g)==([],[]): found.append((m,f'row {i+1} column {j+1}: {s} should be {g[i][j]}'))
        g[i][j]=int(s)
    print(name,enc,'readings:',len(found),*found)
