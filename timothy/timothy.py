"""Draws Timothy the tortoise at every weighing in Gilbert White's journal, to scale.
Length goes as the cube root of weight. Writes timothy.svg. No downloads, no libraries."""
from datetime import date
W = [ # year, month, day, pounds, ounces, note
(1775,8,7,6,13,"First time on the scales"),
(1776,8,20,6,14.5,"Fond of kidney-beans"),
(1777,9,11,6,14.5,"“The scales were not very exact”"),
(1778,10,2,6,11,"No remarks"),
(1779,10,23,6,9.5,"Eating nothing before bed"),
(1780,5,13,6,4,"After a fast of 7 or 8 months"),
(1780,7,3,6,12,"Prefers the hearts of lettuces"),
(1780,8,12,6,15,"Eleven ounces of summer"),
(1780,10,29,6,9.5,"Shouted at in September"),
(1781,4,2,6,8.75,"Eats heartily next day"),
(1781,7,7,7,1,"Put in a tub of water on the 1st"),
(1781,9,10,7,0.75,"Appetite on the decline"),
(1782,5,10,6,11+2/16,"Flooded out in March"),
(1782,8,1,7,3,"The most in the journal"),
(1783,4,17,6,11.25,"“He begins to eat”"),
(1784,5,3,6,13,"Gone within three weeks"),
(1785,5,11,6,11.75,"Will not touch the Dutch lettuce"),
(1786,4,16,6,12+11/16,"After a fast of five months"),
(1787,5,6,6,12.5,"Gone again in June"),
(1788,4,30,6,13+10/16,"Locked up on May 4"),
(1789,4,11,6,14,"“White frost, sun”"),
(1790,5,15,6,12+14/16,"Dandelions, leaves and stalks"),
(1791,3,30,6,11,"Rooks nesting in the high wood"),
(1792,4,9,6,11.5,"“Cuckoo is heard”"),
(1793,3,14,6,5.5,"The last time"),
]
MON="Jan Feb March April May June July Aug Sept Oct Nov Dec".split()
oz=[p*16+o for *_,p,o,_n in W]
FR={0:"",.25:"¼",.5:"½",.75:"¾"}
def lab(p,o):
    q=round(o*4)/4; i=int(q); f=FR[q-i]
    return f"{p} lb "+(f"{i}{f}" if i else f or "0")+" oz"
INK="#3b3226"; SHELL="#b08b4f"; DARK="#6f5430"; SKIN="#8d8a5c"
tort=f'''<symbol id="t" viewBox="-75 -70 150 85" overflow="visible">
<g stroke="{INK}" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round">
<path d="M48,-16 C58,-20 58,-32 65,-35 C74,-38 81,-32 80,-25 C79,-19 71,-18 67,-15 C63,-9 57,-4 47,-5 Z" fill="{SKIN}"/>
<path d="M80,-26 L73,-24.5" fill="none"/><circle cx="72" cy="-30" r="1.7" fill="{INK}" stroke="none"/>
<path d="M-50,-9 L-62,-3 L-50,-4 Z" fill="{SKIN}"/>
<path d="M24,-9 C24,2 27,7 25,12 L41,12 C43,5 45,0 45,-9 Z" fill="{SKIN}"/>
<path d="M-44,-9 C-46,0 -43,6 -46,12 L-29,12 C-27,5 -23,0 -22,-9 Z" fill="{SKIN}"/>
<path d="M29,12 v-3 M33,12 v-3 M37,12 v-3 M-42,12 v-3 M-38,12 v-3 M-34,12 v-3" stroke-width="1"/>
<path d="M-52,-10 C-50,-42 -26,-60 0,-60 C27,-60 47,-42 51,-13 C52,-8 46,-5 40,-5 L-42,-4 C-49,-4 -53,-6 -52,-10 Z" fill="{SHELL}"/>
<path d="M-48,-16 C-20,-12 20,-12 49,-17" fill="none" stroke-width="1.2"/>
<g fill="{DARK}" stroke-width="1.1">
<path d="M-10,-50 L10,-50 L15,-34 L9,-20 L-9,-20 L-15,-34 Z"/>
<path d="M-31,-42 L-16,-48 L-20,-34 L-15,-20 L-31,-21 L-37,-32 Z"/>
<path d="M31,-42 L16,-48 L20,-34 L15,-20 L31,-21 L37,-32 Z"/></g>
<path d="M-38,-14 V-5 M-24,-13 V-4.5 M-8,-12.5 V-4.5 M8,-12.5 V-4.5 M24,-13 V-4.5 M38,-15 V-5" stroke-width="1" fill="none"/>
</g></symbol>'''
WID,HEI=1200,1560
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WID} {HEI}" font-family="Gelasio,Georgia,serif" fill="{INK}">',
'<title>Timothy the tortoise at 25 weighings, to scale</title>',
'<desc>Twenty-five drawings of one tortoise, 1775 to 1793, sized by the cube root of the weight Gilbert White recorded. They look almost the same. Below, the same weights as a line with the scale stretched.</desc>',
f'<defs>{tort}</defs><rect width="{WID}" height="{HEI}" fill="#f7f1e3"/>',
'<text x="60" y="84" font-size="46">Timothy, to scale</text>',
'<text x="60" y="120" font-size="21">Every weighing in Gilbert White’s journal, 1775 to 1793. One tortoise, twenty-five times.</text>']
def use(cx,ground,s,extra=""):
    # symbol units: carapace is 103 wide; feet are at y=12
    return f'<g transform="translate({cx:.1f},{ground:.1f}) scale({s:.4f}) {extra}"><use href="#t" x="-75" y="-82" width="150" height="85"/></g>'
base=1.12; ref=(max(oz))**(1/3)
for k,(y,m,d,p,z,n) in enumerate(W):
    c,r=k%5,k//5; cx=60+108+c*216; g=290+r*196
    s=base*(oz[k])**(1/3)/ref
    o.append(f'<line x1="{cx-88}" x2="{cx+94}" y1="{g+1}" y2="{g+1}" stroke="{INK}" stroke-width="1" opacity=".45"/>')
    o.append(use(cx,g,s))
    o.append(f'<text x="{cx}" y="{g+25}" font-size="16.5" text-anchor="middle">{MON[m-1]} {d}, {y} · {lab(p,z)}</text>')
    o.append(f'<text x="{cx}" y="{g+46}" font-size="14.5" font-style="italic" text-anchor="middle">{n}</text>')
# stretched line
x0,x1,yt,yb=110,1130,1240,1440
D0=date(1775,1,1).toordinal(); D1=date(1794,1,1).toordinal()
X=lambda t:x0+(x1-x0)*(t-D0)/(D1-D0); Y=lambda v:yb-(yb-yt)*(v-98)/(116-98)
o.append('<text x="60" y="1212" font-size="21">The same weights with the scale stretched</text>')
for v,t in((100,"6 lb 4"),(104,"6 lb 8"),(108,"6 lb 12"),(112,"7 lb")):
    o.append(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{INK}" opacity=".18"/><text x="{x0-8}" y="{Y(v)+5:.1f}" font-size="14" text-anchor="end">{t}</text>')
for y in range(1775,1794):
    o.append(f'<text x="{X(date(y,7,1).toordinal()):.1f}" y="{yb+26}" font-size="14" text-anchor="middle">{y}</text>')
P=[(X(date(y,m,d).toordinal()),Y(v)) for (y,m,d,*_),v in zip(W,oz)]
o.append('<polyline fill="none" stroke="#6f5430" stroke-width="2" points="'+" ".join(f"{a:.1f},{b:.1f}" for a,b in P)+'"/>')
for (a,b),w in zip(P,W): o.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="5" fill="{"#b5532a" if w[1] in(7,8,9) else "#f7f1e3"}" stroke="#6f5430" stroke-width="2"/>')
o.append(f'<circle cx="68" cy="1504" r="5" fill="#b5532a" stroke="#6f5430" stroke-width="2"/><text x="82" y="1509" font-size="15">July to September</text><circle cx="222" cy="1504" r="5" fill="#f7f1e3" stroke="#6f5430" stroke-width="2"/><text x="236" y="1509" font-size="15">other months. Weights to the nearest quarter ounce. Length follows the cube root of weight. The posture and markings are invented.</text>')
o.append('</svg>')
open('timothy.svg','w').write("\n".join(o))
print(len(W),min(oz),max(oz),(max(oz)/min(oz))**(1/3), 250*(1-(min(oz)/max(oz))**(1/3)))
su=[v for v,w in zip(oz,W) if w[1] in(7,8,9)]; print('Jul-Sep',min(su),max(su),len(su)); print('other max',max(v for v,w in zip(oz,W) if w[1] not in(7,8,9)))
print(date(1784,5,20).strftime('%A'))
