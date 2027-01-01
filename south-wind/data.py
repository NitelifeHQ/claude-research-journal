# Text XIII of Jones & Plaatje, A Sechuana Reader (1916), p. 37, read off the page picture.
# syllable:tone:note[-note][/ for a sixteenth][. for a dotted note]
# tones: H high, h lowered high, M mid (unmarked), F high-falling, f low-falling, L low
# '|' possible pause, ',' pause, '.' end of sentence
TITLE="phi:H:D3 fɔ:M:B2 ea:H:D3 bo:M:B2 rwa:H:D3 li:h:C#3/ le:H:C#3/ tsa:f:F2-E2 tsi:L:E2 ."
TEXT="""
phi:H:E3 fɔ:M:C3 ea:H:E3 bo:M:C3 rwa:H:E3 | i:h:D#3 ki:H:D#3 le:M:B2 ea:H:D#3 tsa:M:B2 ea:H:D#3 kxa:h:D3 ŋ:H:D3 | li:h:C#3/ le:H:C#3/ tsa:M:A2 tsi:H:C#3 , xo:M:A2 re:M:A2
eo:H:C#3 o:h:C3 tha:H:C3 ta:H:C3 | mo:h:B2 xo:h:Bb2 bɔ:M:G2 nɛ:H:Bb2 bo:H:Bb2. ba:M:G2 be:H:Bb2 li:H:Bb2 | ki:h:A2/ o:f:E2-D2 fi:L:D2 .
ki:H:D3 fa:H:D3 | xo:h:C#3 tlha:H:C#3 xa:h:C3 mo:M:A2 tsa:M:A2 ma:H:C3 i:H:C3 | a:h:B2 a:M:G2 pe:H:B2 ri:H:B2 ku:M:G2 bɔ:M:G2 e:H:B2 i:h:Bb2 bo:h:A2 thi:f:E2-D2 thɔ:L:D2 .
phi:H:D#3 fɔ:H:D#3 li:h:D3/ le:H:D3/ tsa:M:B2 tsi:H:D3 | ba:h:C#3 lu:M:A2 ma:M:A2 la:M:A2 na:M:A2 | xo:M:A2 re:M:A2 eo:H:C#3 o:h:C3 ka:h:B2 a:M:G2 po:M:G2/ la:M:G2 ŋ:H:B2
mo:M:G2 tsa:M:G2 ma:H:B2 i:H:B2 ku:M:G2 bɔ:M:G2 pi:H:B2 li:h:Bb2 | ki:h:A2 ɛ:M:F#2 nɛ:H:A2 eo:h:Ab2 o:h:G2 tha:F:F#2-D2 ta:L:D2 .
phi:H:D#3 fɔ:M:B2 ea:H:D#3 bo:M:B2 rwa:H:D#3 | ea:h:D3 chu:M:B2 bu:M:B2 tla:M:B2 ka:H:D3 na:f:B2-A2 tla:h:C3 , i:H:C#3 ri:H:C#3 le:M:A2 ka:M:A2 chu:M:A2 bu:M:A2 tla:M:A2 ,
mo:M:A2 tsa:M:A2 ma:H:C#3 i:H:C#3 a:M:A2 n:h:C3 na:H:C3 a:M:A2 i:H:C3 cho:H:C3 phɛ:H:C3 lɛ:M:A2 la:M:A2 | ka:H:C3 me:M:A2 mɪ:M:A2 nɔ:M:A2 ea:h:B2 ku:M:G2 bɔ:M:G2
ea:H:B2 xa:F:B2-E2 xwɛ:L:E2 , kxa:H:C3 ba:H:C3 xa:M:A2 re:H:C3 | phi:h:B2 fɔ:M:G2 ea:H:B2 bo:M:G2 rwa:H:B2 | ea:h:Bb2 i:M:G2 tlho:H:Bb2 bo:F:Bb2-G2 xa:M:G2 .
ki:H:E3 fa:H:E3 le:M:C3 tsa:M:C3 tsi:h:D#3 le:h:D3 tlha:H:D3 ba:h:C#3 , le:h:C3 li:H:C3 la:h:B2 , xo:h:Bb2 n:M:G2 na:H:Bb2 se:M:G2 thu:M:G2 ku:M:G2 thu:M:G2 ku:M:G2 ,
mo:M:G2 tsa:M:G2 ma:H:C3 i:H:C3 a:h:B2 ba:H:B2 a:h:Bb2 a:H:Bb2 po:M:G2/ la:M:G2 ku:M:G2 bɔ:M:G2 , ja:F:C#3-B2/ na:H:C#3 phi:H:C#3 fɔ:M:A2 ea:H:C#3 bo:M:A2 rwa:H:C#3
ea:h:C3 i:M:A2 nɛ:H:C3. la:h:B2 | ea:H:B2 re:M:G2 le:M:G2 tsa:M:G2 tsi:H:B2 ki:h:Bb2 ɛ:M:G2 nɛ:H:Bb2 eo:h:A2 o:h:Ab2 tha:F:G2-D2 ta:L:D2 .
"""
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def midi(n):
    b=PC[n[0]]+(n[1]=='#')-(n[1]=='b'); return b+12*(int(n[-1])+1)
def parse(t):
    out=[]
    for w in t.split():
        if w in '|,.': out.append(w); continue
        s,tn,n=w.split(':'); dur=2
        if n[-1]=='/': dur=1;n=n[:-1]
        if n[-1]=='.': dur=3;n=n[:-1]
        out.append((s,tn,[midi(x) for x in n.split('-')],dur))
    return out

if __name__=='__main__':
    # does the music agree with the tone marks printed under it?
    from collections import Counter
    S=parse(TITLE)+parse(TEXT); ev=[x for x in S if isinstance(x,tuple)]
    print('syllables',len(ev),'notes',sum(len(e[2]) for e in ev),Counter(e[1] for e in ev))
    ref=None; h=Counter(); hh=Counter(); mid=Counter(); odd=[]
    sent=[];cur=[]
    for x in S:
        if not isinstance(x,tuple):
            if x=='.': sent.append(cur);cur=[];ref=None
            continue
        s,t,n,d=x; cur.append(x)
        if t in 'Hh':
            if ref is not None:
                (h if t=='H' else hh)[n[0]-ref]+=1
                if n[0]-ref!=(0 if t=='H' else -1): odd.append((len(sent),s,t,n[0]-ref))
            ref=n[0]
        elif t=='M' and ref is not None: mid[n[0]-ref]+=1
    print('plain high minus last high',h);print('lowered high minus last high',hh);print('mid minus last high',mid);print(odd)
    for c in sent: 
        H=[x[2][0] for x in c if x[1] in 'Hh']; print(len(c),''.join(x[0] for x in c)[:20],'first',H[0],'last high',H[-1],'drop',H[0]-H[-1],'end',c[-1][2][-1], 'lowered',sum(x[1]=='h' for x in c))
