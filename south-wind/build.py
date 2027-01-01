from data import *
import json,html
fix={'chu':'cƪu','cho':'cʃhɔ','mɪ':'mɪ'}
EN=["The South Wind and the Sun.",
"The South Wind and the Sun once had a dispute about which of the two was the stronger.",
"Just then a traveler appeared, wearing a cloak that was warm.",
"The Wind and the Sun agreed that whoever could get the traveler’s cloak off first was the strong one.",
"The South Wind blew hard, and the more it blew,",
"the more the traveler wrapped himself in the folds of his cloak. At last the South Wind gave up.",
"Then the Sun came out, and it was hot, until it was so warm",
"that the traveler took off his cloak. So the South Wind gave in, and said that the Sun was the strong one."]
S=parse(TITLE)+parse(TEXT)
rows=[];cur=[];sn=0;cm=0
for x in S:
    cur.append(x if isinstance(x,tuple) else x)
    if x=='.': rows.append(cur);cur=[];sn+=1;cm=0
    if x==',':
        cm+=1
        if (sn==4 and cm==2) or (sn==5 and cm==3): rows.append(cur);cur=[]
assert len(rows)==8,len(rows)
NOTE=['C','C♯','D','D♯','E','F','F♯','G','A♭','A','B♭','B']
def svg(r,i,w=1000):
    n=sum(isinstance(x,tuple) for x in r); gaps=sum(not isinstance(x,tuple) for x in r[:-1])
    u=min(30,(w-50)/(n+gaps*.55)); x=30; P=[];js=[];y=lambda m:18+(53-m)*6.4
    o=[f'<svg viewBox="0 0 {w} 150" role="img" aria-label="Row {i+1}: {html.escape(EN[i])}">']
    for m in (40,45,50): o.append(f'<line x1="18" x2="{w-10}" y1="{y(m):.1f}" y2="{y(m):.1f}" class="g"/>')
    last=None
    for e in r:
        if not isinstance(e,tuple):
            x+=u*.55; last=None; js.append({'p':{'|':.13,',':.34,'.':.75}[e]}); continue
        s,t,ns,d=e; s=fix.get(s,s); k=len(js)
        a=x+u*.14;b=x+u*.86
        pts=[(a,y(ns[0])),(b,y(ns[-1]))]
        if last: o.append(f'<line x1="{last[0]:.1f}" y1="{last[1]:.1f}" x2="{a:.1f}" y2="{pts[0][1]:.1f}" class="j"/>')
        o.append(f'<line data-k="{k}" x1="{a:.1f}" y1="{pts[0][1]:.1f}" x2="{b:.1f}" y2="{pts[1][1]:.1f}" class="n {"hi" if t in "HhF" else "lo"}"/>')
        o.append(f'<text data-k="{k}" x="{x+u/2:.1f}" y="142" class="s">{s}</text>')
        last=pts[1]; x+=u
        js.append({'n':ns,'d':d,'t':t})
    o.append('</svg>'); return '\n'.join(o),js
V=[svg(r,i) for i,r in enumerate(rows)]
css='''
:root{--paper:#f6f1e4;--ink:#2b2622;--soft:#7c7264;--hi:#b4491f;--lo:#35627c;--line:#ddd3bd}
@media(prefers-color-scheme:dark){:root{--paper:#1f1c19;--ink:#eee5d4;--soft:#a99d8b;--hi:#ec8a58;--lo:#85b5d0;--line:#3c362f}}
body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.55 Georgia,"Noto Serif","DejaVu Serif",serif}
main{max-width:940px;margin:auto;padding:36px 20px 80px}h1{font-size:32px;line-height:1.2;margin:0 0 8px}h2{font-size:22px;margin:44px 0 6px}
p{max-width:640px}button{font:inherit;color:var(--ink);background:none;border:1px solid var(--soft);border-radius:4px;padding:8px 16px;cursor:pointer;min-height:44px}
button:hover{border-color:var(--hi)}button:focus-visible{outline:3px solid var(--hi);outline-offset:2px}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:22px 0}.row{border-top:1px solid var(--line);padding:12px 0 8px}
.row>div{display:flex;gap:14px;align-items:center}.row p{margin:0;font-size:17px}.w{overflow-x:auto}.w svg{display:block;min-width:820px;width:100%}
.g{stroke:var(--line);stroke-width:1}.j{stroke:var(--soft);stroke-width:1;opacity:.4}.n{stroke-width:5;stroke-linecap:round}
.hi{stroke:var(--hi)}.lo{stroke:var(--lo)}.s{font-size:12.5px;text-anchor:middle;fill:var(--soft)}
.n.on{stroke-width:10}.s.on{fill:var(--ink);font-weight:bold}.small{font-size:16px;color:var(--soft)}a{color:var(--lo)}'''
body=''.join(f'<div class="row"><div><button data-r="{i}" aria-label="Play row {i+1}">Play</button><p>{html.escape(EN[i])}</p></div><div class="w">{V[i][0]}</div></div>\n' for i in range(8))
nama=[("meat",[45-2,40],[40],'f'),("sit with your legs stretched out. It can also mean: take longer over it",[45],[49],'M'),("Namaqualand, the country",[49,40],[40],'F')]
nj=[[{'n':a,'d':4 if t!='M' else 2,'t':t},{'n':b,'d':2,'t':'L' if t!='M' else 'H'},{'p':.3}] for _,a,b,t in nama]
nb=''.join(f'<div class="bar" style="margin:10px 0"><button data-m="{i}" aria-label="Play nama, {n[0]}">nama</button><span>{n[0]}</span></div>' for i,n in enumerate(nama))
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The South Wind and the Sun, hummed</title><style>{css}</style></head><body><main>
<h1>The South Wind and the Sun, hummed</h1>
<p>In London, in 1915 or 1916, Solomon Plaatje told this fable in Sechuana, and Daniel Jones wrote down how his voice went up and down, as notes on a staff. This page plays the notes. It is a plain hum with the words taken out. It is not his voice.</p>
<div class="bar"><button id="all">Play the whole story</button><button id="stop">Stop</button><label><input type="checkbox" id="slow"> slowly</label></div>
<p class="small">Each dash is one syllable, and higher is higher. Red syllables are the high ones, blue the others. Watch the red ones come down like stairs.</p>
{body}
<h2>One word, three tunes</h2>
<p>From a conversation in the same book. The letters are the same each time. Jones printed no notes for these, so I made them from his description of the tones.</p>
{nb}
<h2>How far to trust it</h2>
<p class="small">The pitches are read off page 37 of <a href="https://archive.org/details/sechuanareaderin00joneuoft">A Sechuana Reader</a> (1916), for a man’s voice. Jones says they give an approximate idea. The speed, the length of the pauses and the sound of the hum are mine. The English is mine, after the book’s two translations. The spelling is the book’s, without its tone marks.</p>
</main><script>
const R={json.dumps([v[1] for v in V])},M={json.dumps(nj)};let ac,g,timers=[],osc=[];
const f=m=>440*2**((m-69)/12);
function stop(){{timers.forEach(clearTimeout);timers=[];osc.forEach(o=>{{try{{o.stop()}}catch(e){{}}}});osc=[];document.querySelectorAll('.on').forEach(e=>e.classList.remove('on'))}}
function play(list,els){{stop();ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();
const o=ac.createOscillator(),lp=ac.createBiquadFilter();g=ac.createGain();
o.setPeriodicWave(ac.createPeriodicWave(new Float32Array(9),new Float32Array([0,1,.7,.45,.28,.16,.1,.06,.03])));
lp.type='lowpass';lp.frequency.value=900;o.connect(lp);lp.connect(g);g.connect(ac.destination);g.gain.value=0;
const q=document.getElementById('slow').checked?.2:.105;let t=ac.currentTime+.12,t0=ac.currentTime;
list.forEach((row,ri)=>row.forEach((e,k)=>{{if(e.p){{t+=e.p*(q/.105);return}}
const beats=e.n.length>1&&e.d<3?e.d*e.n.length:e.d,d=beats*q,v=e.t=='L'?.16:.34;
g.gain.setTargetAtTime(v,t,.012);g.gain.setTargetAtTime(.03,t+d-.03,.012);
o.frequency.setTargetAtTime(f(e.n[0]),t,.008);if(e.n.length>1)o.frequency.setTargetAtTime(f(e.n[1]),t+d*.35,d*.16);
if(els){{const E=els[ri].querySelectorAll('[data-k="'+k+'"]');timers.push(setTimeout(()=>E.forEach(x=>x.classList.add('on')),(t-t0)*1000),setTimeout(()=>E.forEach(x=>x.classList.remove('on')),(t+d-t0)*1000))}}
t+=d;const nx=row[k+1];if(!nx||nx.p)g.gain.setTargetAtTime(0,t-.02,.015)}}));
o.start();o.stop(t+.3);osc=[o];window.__len=t-t0}}
const rows=[...document.querySelectorAll('.row')];
document.getElementById('all').onclick=()=>play(R,rows);document.getElementById('stop').onclick=stop;
document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>play([R[b.dataset.r]],[rows[b.dataset.r]]));
document.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>play([M[b.dataset.m]],null));
</script></body></html>'''
open('index.html','w').write(page)
# standalone picture of sentence one
s,_=V[1]
c={'--line':'#ddd3bd','--soft':'#7c7264','--hi':'#b4491f','--lo':'#35627c','--ink':'#2b2622'}
st=css[css.index('.g{'):css.index('.n.on')]
for k,v in c.items(): st=st.replace(f'var({k})',v)
inner=s.split('\n',1)[1].rsplit('\n',1)[0]
open('first-sentence.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 200" font-family="Georgia,DejaVu Serif,serif"><style>{st}</style><rect width="1000" height="200" fill="#f6f1e4"/><g transform="translate(0,10)">{inner}</g><text x="30" y="184" font-size="15" fill="#2b2622">{EN[1]}</text></svg>')
