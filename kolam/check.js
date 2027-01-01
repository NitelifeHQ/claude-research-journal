// node check.js   Checks the drawings, and counts how often a random symmetrical drawing is one line.
const fs=require('fs'),src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const mod={exports:{}};new Function('module',src)(mod);const K=mod.exports;
// Loops counted a second way, by joining the ends of pieces at each crossing (union-find).
function loops2(D,C){
  const id={},p=[];const f=i=>p[i]===i?i:(p[i]=f(p[i]));const get=k=>{if(!(k in id)){id[k]=p.length;p.push(p.length)}return id[k]};
  const DX=[1,0,-1,0],DY=[0,1,0,-1];let lone=0;
  for(const [x,y] of D){const s=[0,1,2,3].filter(k=>C.has((x+DX[k]/2)+','+(y+DY[k]/2)));if(!s.length){lone++;continue}
    // at each crossing there are two strands, named by whether they go up to the right or down to the right
    for(let i=0;i<s.length;i++){const a=s[i],b=s[(i+1)%s.length];
      const end=(k,turn)=>{const tx=-DY[k]*turn-DX[k],ty=DX[k]*turn-DY[k];return (x+DX[k]/2)+','+(y+DY[k]/2)+(tx*ty>0?'/':'\\')};
      p[f(get(end(a,1)))]=f(get(end(b,-1)));}}
  return lone+new Set(p.map((_,i)=>f(i))).size}
const first=Math.floor(Date.UTC(2027,0,1)/864e5);let none=[],worst=0,same=new Set(),shapes={};
for(let d=first;d<first+730;d++){const g=K.design(d);if(!g){none.push(new Date(d*864e5).toISOString().slice(0,10));continue}
  if(K.trace(g.D,g.C).length!==1||loops2(g.D,g.C)!==1||!K.connected(g.D,g.C))throw Error('bad day '+d);
  const around=g.line.reduce((a,s)=>a+s.steps,0);if(around!==4*g.D.length)throw Error('line misses part of a dot '+d); // every side of every dot, once
  worst=Math.max(worst,g.tries);same.add(g.n+g.shape+[...g.C].sort().join(' '));shapes[g.n+g.shape+g.sym]=(shapes[g.n+g.shape+g.sym]||0)+1}
console.log('730 days from Jan 1, 2027: all single lines. Different drawings:',same.size,' days without one:',none.length,none.slice(0,4).join(' '),' most tries:',worst);console.log(shapes);
console.log('\nShare of single lines among random drawings with every dot joined up (each link a coin toss):');
const r=K.rng(2027);
for(const [n,s] of [[3,'square'],[5,'square'],[7,'square'],[5,'diamond'],[7,'diamond'],[9,'diamond']])for(const sym of ['mirror','fold','turn','none']){
  const D=K.dots(n,s);let O=K.orbits(D,sym==='none'?'turn':sym);if(sym==='none')O=O.flat().map(e=>[e]);
  let ok=0,one=0,tot=0,least=1e9;const diag=D.filter(d=>d[0]===d[1]).length;while(ok<4000&&tot<3e6){tot++;const C=new Set();for(const o of O)if(r()<.5)for(const e of o)C.add(e);if(!K.connected(D,C))continue;ok++;const L=K.trace(D,C).length;if(ok<200&&L!==loops2(D,C))throw Error('counts differ');if(L===1)one++;least=Math.min(least,L);if(sym==='mirror'&&L<diag)throw Error('the rule is wrong')}
  console.log(String(n).padStart(2),s.padEnd(8),sym.padEnd(7),'choices',String(O.length).padStart(3),' drawings',String(ok).padStart(5),' one line',ok?(100*one/ok).toFixed(1)+'%':'-',' fewest lines',least,' dots on a diagonal',diag)}
