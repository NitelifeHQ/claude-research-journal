"""The Long Goodbye: a catch for three equal voices. Notes, words, and a note-by-note check.
Each line is 36 quarter-note beats (12 bars of 3/4), starting on the upbeat. Pitch, beats, syllable."""
A="""D4 1 The|G4 2 night|G4 1 is|E4 2 young,|E4 1 the|F#4 2 lamps|A4 1 are|G4 2 lit,|A4 1 And|B4 2 round|B4 1 once|C5 2 more|B4 1 the|A4 2 wine|F#4 1 shall|R 1|A4 1 go,|R 2|A4 1 go,|R 2|B4 4 go!"""
B="""D5 1 There's|B4 2 beds|B4 1 for|C5 2 ten,|C5 1 there's|D5 2 logs|C5 1 for|B4 2 twelve,|A4 1 So|G4 2 stretch|G4 1 your|A4 2 legs|G4 1 and|F#4 2 feel|D4 1 at|R 2|G4 1 home,|R 2|G4 1 home,|R 2|G4 3 home!"""
C="""B4 1 A|D5 2 no-|D5 1 ther|E5 2 song!|C5 1 A-|A4 2 no-|C5 1 ther|D5 2 slice!|D5 1 You|E5 2 on-|E5 1 ly|E5 2 have|B4 1 to|D5 2 mur-|C5 1 mur|B4 1 please,|R 2|B4 1 please,|R 2|D5 5 please!"""
S={'C':0,'D':2,'E':4,'F#':6,'G':7,'A':9,'B':11}
midi=lambda p:12*(int(p[-1])+1)+S[p[:-1]]
def parse(s):
    out=[];t=0
    for x in s.split('|'):
        f=x.split(); d=int(f[1])
        if f[0]!='R': out.append((t,d,f[0],f[2]))
        t+=d
    return out,t
L={k:parse(v) for k,v in dict(A=A,B=B,C=C).items()}
def at(k,b):
    for t,d,p,w in L[k][0]:
        if t<=b<t+d: return p
if __name__=="__main__":
    print({k:v[1] for k,v in L.items()})
    prev=None
    for combo in ("AB","BC","AC"):
        bad=[];par=[]
        last=None
        for b in range(36):
            p=[at(k,b) for k in combo]
            if None in p: last=None; continue
            m=[midi(x) for x in p]; iv=abs(m[0]-m[1])%12
            if iv in(1,2,6,10,11): bad.append((b,p))
            if last and last[0]!=m[0] and last[1]!=m[1] and iv in(0,7) and abs(last[0]-last[1])%12==iv and (m[0]-last[0])*(m[1]-last[1])>0: par.append((b,p))
            last=m
        print(combo,"dissonant beats:",bad,"parallel 5ths/8ves:",par)
    for b in range(36):
        p=[at(k,b) for k in "ABC"]; print((b+2)//3 if b else 0,(b+2)%3+1,p, end=' ; ')
    print()
    ev=sorted((t,w,p) for k in "ABC" for t,d,p,w in L[k][0] if t>=22)
    print(' '.join(f"{w}({p})" for t,w,p in ev))
