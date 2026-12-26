"""Sing the catch with espeak-ng syllables re-pitched by the WORLD vocoder."""
import subprocess,io,numpy as np,soundfile as sf,pyworld as pw
from catch import L,midi
SR=22050; BEAT=60/138
PH={'The':"D@",'night':"naIt",'is':"Iz",'young,':"jVN",'the':"D@",'lamps':"lamps",'are':"A@",'lit,':"lIt",'And':"and",'and':"and",'round':"raUnd",
'once':"wVns",'more':"mO@",'wine':"waIn",'shall':"Sal",'go,':"goU",'go!':"goU","There's":"De@z","there's":"De@z",'beds':"bEdz",'for':"fO@",'ten,':"tEn",
'logs':"l0gz",'twelve,':"twElv",'So':"soU",'stretch':"strEtS",'your':"jO@",'legs':"lEgz",'feel':"fi:l",'at':"at",'home,':"hoUm",'home!':"hoUm",
'A':"a2",'A-':"a2",'no-':"nV",'ther':"D3",'song!':"s0N",'slice!':"slaIs",'You':"ju:",'on-':"oUn",'ly':"li",'have':"hav",'to':"tu:",'mur-':"m3:",'mur':"m3",'please,':"pli:z",'please!':"pli:z"}
VOW=set("@aIVAEO0ei:u3oU2")
def syll(w,voice):
    r=subprocess.run(["espeak-ng","-v",voice,"-s","130","--stdout",f"[[{PH[w]}]]"],capture_output=True).stdout
    x,sr=sf.read(io.BytesIO(r)); e=np.abs(x)>0.01; i=np.where(e)[0]; x=x[max(0,i[0]-200):i[-1]+200]
    f0,t=pw.harvest(x,sr,frame_period=5); return x,sr,f0,pw.cheaptrick(x,f0,t,sr),pw.d4c(x,f0,t,sr)
cache={}
def note(w,m,dur,voice):
    if (w,voice) not in cache: cache[w,voice]=syll(w,voice)
    x,sr,f0,sp,ap=cache[w,voice]; n=len(f0); N=int(dur/0.005)
    e=np.log(sp[:, :200].sum(1)+1e-12); v=np.where((f0>0)&(e>e.max()-2.2))[0]; a,b=v[0],v[-1]
    a2=a+min(6,(b-a)//4); b2=b-min(6,(b-a)//4); head,tail=a2,n-b2; mid=max(N-head-tail,8)
    idx=np.concatenate([np.arange(a2),np.linspace(a2,b2-1,mid),np.arange(b2,n)]).round().astype(int)
    T=len(idx); hz=440*2**((m-69)/12); k=np.arange(T)*0.005
    vib=np.where(k>0.35,0.006*np.sin(2*np.pi*5.2*k),0); g=hz*(1+vib)*(f0[idx]>0)
    y=pw.synthesize(g,sp[idx].copy(order='C'),ap[idx].copy(order='C'),sr,5.0)
    y/=np.sqrt(np.mean(y**2))+1e-9; f=int(.01*sr); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    return y,sr,head*0.005
def part(k,voice,shift):
    buf=np.zeros(int((33*BEAT+1)*SR)); 
    for t,d,p,w in L[k][0]:
        gap=.05 if d>1 else .02
        y,sr,_=note(w,midi(p)+shift,d*BEAT-gap,voice); i=int((t*BEAT+.1)*SR)
        g=1.25 if w[:2] in('go','ho','pl') else 1
        y=y[:len(buf)-i]; buf[i:i+len(y)]+=y*g*.09
    return buf
if __name__=="__main__":
    V=[("en-gb+m3",-12,.5),("en-gb+m7",-12,.2),("en-us+m1",-12,.8)]
    P=[{k:part(k,v,s) for k in "ABC"} for v,s,_ in V]
    sec=int(33*BEAT*SR); out=np.zeros((sec*8+SR*3,2))
    for vi,(_,_,pan) in enumerate(V):
        for j,k in enumerate("ABCABC"):
            i=(vi+j)*sec; b=P[vi][k]; out[i:i+len(b),0]+=b*np.cos(pan*np.pi/2); out[i:i+len(b),1]+=b*np.sin(pan*np.pi/2)
    rng=np.random.default_rng(1); ir=rng.normal(size=(int(.9*SR),2))*np.exp(-np.arange(int(.9*SR))/(.22*SR))[:,None]
    from scipy.signal import fftconvolve
    wet=np.stack([fftconvolve(out[:,c],ir[:,c])[:len(out)] for c in(0,1)],1); wet*=.16*out.std()/wet.std()
    out=out+wet; out=np.tanh(out*.8/np.abs(out).max()*1.3); out*=.89/np.abs(out).max()
    sf.write("catch.wav",out,SR); 
    # pitch check on dry parts
    bad=0;tot=0
    for vi in range(3):
        for k in "ABC":
            x=P[vi][k]; f0,t=pw.harvest(x,SR,f0_floor=80,f0_ceil=700)
            for t0,d,p,w in L[k][0]:
                q=f0[int((t0*BEAT+.1+.12)/.005):int((t0*BEAT+.1+d*BEAT*.75)/.005)]; q=q[q>0]; tot+=1
                c=1200*np.log2(np.median(q)/(440*2**((midi(p)-12-69)/12))) if len(q) else 9999
                if abs(c)>40: bad+=1; print(vi,k,w,p,round(c))
    print("notes checked",tot,"off by >40 cents",bad)
    import sys
    if "--listen" in sys.argv:
        from faster_whisper import WhisperModel
        from scipy.signal import resample_poly
        x=resample_poly(out.mean(1),320,441).astype("float32"); sr=16000; S=33*BEAT
        m=WhisperModel("small.en",compute_type="int8")
        names="1 alone|2+1|3+2+1|1+3+2|2+1+3|3+2+1|3+2|3 alone".split("|")
        for i,n in enumerate(names):
            for lab,o in (("line",0),("last bars",21.5*BEAT)):
                h=x[int((i*S+o)*sr):int((i+1)*S*sr)]
                print(n,"|",lab,"|"," ".join(t.text for t in m.transcribe(h,beam_size=5,condition_on_previous_text=False)[0]))
