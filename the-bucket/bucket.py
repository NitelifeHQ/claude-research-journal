"""The bucket: Cheney's dripping faucet (Wood Notes Wild, 1892, p. 3) as sound.
First as he wrote it, on a small reed; then as water, two octaves higher.
Tempo is my choice (he gives none). Needs numpy; writes bucket.wav."""
import numpy as np, wave, random, statistics as st
# Cheney's faucet, Wood Notes Wild (1892), p. 3, read by eye. () = beamed pair of eighths. n natural, # sharp, f flat sign; bare e,b take the key signature.
LINES=["b c d c c bn e' e' d e' e' e' en' en' f'",
"en' f' (d b) d (en' f') ef' e' c# d (e' d) b b (a b) b",
"b (b a) c f' (d b) e' e' (c f) c c (a f) (c e') d (e' d)",
"(c f') (c a) (b d) b (b e') d (a c) c a b d (bn c) c d bf",
"d (e' c) (d e') c b bn c (d b) c c bn d c",
"d (g' f') (c e') c bn (c e') (d f') c c (c g') c c"]
STEP={'f':-3,'a':-1,'b':0,'c':1,'d':2,"e'":3,"f'":4,"g'":5}
def parse():
    out=[]
    for i,l in enumerate(LINES):
        pair=False
        for t in l.split():
            if t[0]=='(': pair=True
            u=t.strip('()'); n=u.rstrip("'"); acc=n[1:] ; name=n[0]+("'" if "'" in u else '')
            midi={'f':65,'a':69,'b':70,'c':72,'d':74,"e'":75,"f'":77,"g'":79}[name]
            if acc=='n': midi+=1
            if acc=='#': midi+=1
            out.append(dict(line=i,name=name,acc=acc,midi=midi,dur=.5 if pair else 1,step=STEP[name]))
            if t[-1]==')': pair=False
    return out
SR=44100; rng=np.random.default_rng(1892); BEAT=60/126
N=parse(); total=sum(n['dur'] for n in N)*BEAT
def hz(m): return 440*2**((m-69)/12)
def put(buf,t,x):
    i=int(t*SR); buf[i:i+len(x)]+=x[:len(buf)-i]
def reed(f,d):
    t=np.arange(int((d+.08)*SR))/SR
    x=sum(np.sin(2*np.pi*f*k*t)/k**1.6 for k in range(1,8))
    env=np.minimum(1,t/.025)*np.clip((d+.05-t)/.07,0,1)
    return .22*x*env
def drop(f):
    # a ringing bubble: decaying sine, pitch creeping up a few per cent, after a faint tick of impact
    t=np.arange(int(.35*SR))/SR
    tau=.045*(2000/f)**.5
    ph=2*np.pi*f*(t+.03*(t-.05*(1-np.exp(-t/.05))))
    x=np.sin(ph)*np.exp(-t/tau)*np.minimum(1,t/.0015)
    tick=rng.normal(size=300)*np.exp(-np.arange(300)/40)*.05
    x=np.concatenate([np.zeros(int(.012*SR)),x]); x[:300]+=tick
    return .8*x
def room(x):
    # the bucket: a short, slightly metallic tail
    n=int(.5*SR); ir=rng.normal(size=n)*np.exp(-np.arange(n)/SR/.09)*.02
    for d,g in ((.0011,.25),(.0023,.2),(.0037,.15),(.0061,.1)): ir[int(d*SR)]+=g
    ir[0]=1; L=len(x)+n
    return np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)
a=np.zeros(int((total+1)*SR)); b=a.copy(); t=0; times=[]
for n in N:
    d=n['dur']*BEAT; times.append((t,n['midi']))
    put(a,t,reed(hz(n['midi']),d*.86))
    put(b,t+rng.normal(0,.004)+.02,drop(hz(n['midi']+24))*rng.uniform(.75,1))
    t+=d
b=room(b); a*=.7/abs(a).max(); b*=.85/abs(b).max()
gap=np.zeros(int(1.5*SR)); out=np.concatenate([np.zeros(SR//4),a,gap,b])
if __name__=='__main__':
    w=wave.open('bucket.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()
    # check: read every note back out of the sound
    off={'reed':SR//4,'water':SR//4+len(a)+len(gap)}
    for name,shift in (('reed',0),('water',24)):
        ok=0
        for tt,m in times:
            i=off[name]+int((tt+.035)*SR); s=out[i:i+int(.12*SR)]*np.hanning(int(.12*SR))
            F=np.abs(np.fft.rfft(s,1<<17)); fr=np.fft.rfftfreq(1<<17,1/SR); z=(fr>300)&(fr<4000)
            p=69+12*np.log2(fr[z][F[z].argmax()]/440); ok+=abs(p-m-shift)<.5
        print(name,ok,'of',len(times),'notes read back')
    print(len(out)/SR,'seconds')
    # the counts in the README
    m=[n['midi'] for n in N]; T=[n['dur']==.5 for n in N]
    within=[];other=[];i=0
    starts=set()
    while i<len(N):
        if T[i]: within.append(abs(m[i+1]-m[i])); starts.add(i); i+=2
        else: i+=1
    other=[abs(m[k+1]-m[k]) for k in range(len(m)-1) if k not in starts]
    print('range',min(m),max(m),[round(440*2**((x-69)/12)) for x in (min(m),max(m))])
    print('within pairs mean',st.mean(within),'elsewhere',st.mean(other),'repeats within',within.count(0),'elsewhere',other.count(0),len(other))
    al=[abs(m[k+1]-m[k]) for k in range(len(m)-1)]
    r=random.Random(1); c=0
    for _ in range(20000):
        c+= st.mean(r.sample(al,len(within)))>=st.mean(within)
    print('random choice as large',c/20000)
    print('pairs per line',[sum(T[i] for i,n in enumerate(N) if n['line']==l)//2 for l in range(6)])
    # whole order: is it more stepwise than a shuffle of the same drops?
    o=st.mean(al); k=0; L=[]
    for _ in range(20000):
        s=m[:]; r.shuffle(s); v=st.mean(abs(a-b) for a,b in zip(s,s[1:])); L.append(v); k+= v<=o
    print('mean leap',o,'shuffled',st.mean(L),'share as small',k/20000)
    print('repeated note',al.count(0),'of',len(al))
    for f in (349.2,784,349.2*4,784*4,8660): print(f,'Hz bubble diameter mm',round(2*3260/f,2))
