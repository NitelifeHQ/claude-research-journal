// node picture.js   Writes one-day.svg: one morning's drawing at four hours of the same day.
const fs=require('fs'),src=fs.readFileSync(__dirname+'/index.html','utf8').match(/<script id="core">([\s\S]*?)<\/script>/)[1];
const mod={exports:{}};new Function('module',src)(mod);const K=mod.exports;
const day=Math.floor(Date.UTC(2027,0,2)/864e5),S=400;
const H=[[318,'5:18 in the morning','#2f2a2b'],[345,'5:45','#433634'],[800,'1:20 in the afternoon','#a57c5c'],[1260,'9 in the evening','#2a2425']];
let o=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${S*2+30} ${S*2+90}" font-family="Georgia,serif" font-size="16"><title>One kolam at four hours of one day</title><rect width="100%" height="100%" fill="#1b1714"/>`;
H.forEach(([m,t,bg],i)=>{const g=K.grains(day,m,.042),u=S/(g.g.n+1.6),x0=10+(i%2)*(S+10),y0=10+(i>>1)*(S+40),f=v=>Math.round((S/2+v*u)*2)/2;
 let X=0,Y=0,d='';for(const q of g.G){const a=f(q[0]),b=f(q[1]);d+=(d?`m${a-X} ${b-Y}`:`M${a} ${b}`)+'h0';X=a;Y=b}
 o+=`<g transform="translate(${x0} ${y0})"><rect width="${S}" height="${S}" fill="${bg}"/>`;
 const c=m===800?'#fffcf4':'#d9d2cc';
 o+=`<path d="${g.g.D.map(p=>`M${f(p[0])} ${f(p[1])}h0`).join('')}" stroke="${c}" stroke-width="4" stroke-linecap="round" opacity="${m<400?.9:m<900?.5:.25}"/><path d="${d}" stroke="${c}" stroke-width="2" stroke-linecap="round" fill="none"/><text x="${S/2}" y="${S+21}" fill="#efe6d8" text-anchor="middle">${t}</text></g>`});
fs.writeFileSync(__dirname+'/one-day.svg',o+'</svg>\n');console.log(o.length);
