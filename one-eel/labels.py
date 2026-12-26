import numpy as np
def eel(x0,y0,x1,y1,depth,amp,waves,phase=0,n=90):
    """tail at x0,y0, head at x1,y1. returns spine, normals, half-widths"""
    L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L
    u=np.linspace(0,1,n)                       # 0 tail .. 1 head
    w=amp*(1.15-.75*u)*np.sin(2*np.pi*waves*u+phase); w-=w[0]*(1-u)+w[-1]*u
    x=x0+(x1-x0)*u-uy*w; y=y0+(y1-y0)*u+ux*w
    dx,dy=np.gradient(x),np.gradient(y); m=np.hypot(dx,dy); tx,ty=dx/m,dy/m
    hw=depth/2*np.minimum(1,(u/.55)**.75)*np.interp(u,[0,.84,.90,.95,.975,.99,1],[1,1,.93,.74,.58,.40,.12])
    return u,x,y,tx,ty,hw
def P2(xs,ys): return 'M'+'L'.join(f'{p:.1f} {q:.1f}' for p,q in zip(xs,ys))+'Z'
def small(cx,cy,l,fill,stroke):
    u,x,y,tx,ty,hw=eel(cx-l/2,cy-3,cx+l/2,cy+3,7.5,4.2,1.5,.4,40)
    a(f'<path d="{P2(np.r_[x+ty*hw,(x-ty*hw)[::-1]],np.r_[y-tx*hw,(y+tx*hw)[::-1]])}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>')

# ---- title
T(60,92,'One eel, four dams, five nights',66,w=700)
TT(60,140,['In November 2023 an American eel left a creek in Pennsylvania and swam down the Susquehanna River to the sea.',
 'She carried a transmitter, and nine sets of receivers in the river heard her go by.'],25)

# ---- map labels
def lab(n,lo,la,dx,dy,anc,s=22,**k):
    x,y=P(lo,la); T(x+dx,y+dy,n,s,anchor=anc,**k)
lab('Harrisburg',-76.883,40.252,18,-8,'start')
lab('Marietta',-76.620,40.057,-6,38,'end')
lab('Port Deposit',-76.131,39.608,-18,10,'end')
lab('Havre de Grace',-76.083,39.549,-20,8,'end')
TT(P(-76.043,0)[0],Y(39.523),['Chesapeake','Bay'],20,1.15,anchor='middle',fill='#eef2ef',it=True)
TT(50,Y(40.262)+62,['Her creek, the','Conodoguinet'],20,fill=SOFT,it=True)
x,y=P(-76.98,39.42)
# scale + north
sx,sy=640,335
a(f'<path d="M{sx} {sy-6}V{sy}H{sx+16.093*K:.1f}V{sy-6}" fill="none" stroke="{SOFT}" stroke-width="2"/>'); T(sx+8.05*K,sy+24,'10 miles, north is up',18,SOFT,'middle')

# ---- the eel
u,x,y,tx,ty,hw=eel(70,800,650,1040,46,62,1.75,.3,110)
nx,ny=ty,-tx      # towards her back
fin=np.interp(u,[0,.03,.10,.5,.68,.72],[2,7,11,11,7,0]); an=np.interp(u,[0,.03,.10,.45,.60,.63],[2,7,10,9,5,0])
a(f'<path d="{P2(np.r_[x+nx*(hw+fin),(x-nx*(hw+an))[::-1]],np.r_[y+ny*(hw+fin),(y-ny*(hw+an))[::-1]])}" fill="#7f9092"/>')
a(f'<path d="{P2(np.r_[x+nx*hw,(x-nx*hw)[::-1]],np.r_[y+ny*hw,(y-ny*hw)[::-1]])}" fill="{INK}"/>')
k=(u>.02); b=-.12
a(f'<path d="{P2(np.r_[(x+nx*hw*b)[k],(x-nx*hw)[k][::-1]],np.r_[(y+ny*hw*b)[k],(y-ny*hw)[k][::-1]])}" fill="#b4c0be"/>')
def at(q,h): i=int(q*(len(u)-1)); return x[i]+nx[i]*hw[i]*h, y[i]+ny[i]*hw[i]*h, math.degrees(math.atan2(ty[i],tx[i]))
ex,ey,_=at(.958,.20); a(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="6.6" fill="#d8c98a"/><circle cx="{ex:.1f}" cy="{ey:.1f}" r="4.4" fill="{INK}"/><circle cx="{ex+1.6:.1f}" cy="{ey-1.8:.1f}" r="1.5" fill="#fff"/>')
fx,fy,ang=at(.80,-.25); a(f'<g transform="translate({fx:.1f} {fy:.1f}) rotate({ang:.1f})"><path d="M0 -6C-14 -10 -36 -2 -40 8C-30 16 -10 12 0 7Z" fill="#5d6f72"/></g>')
g0,g1=at(.835,.35),at(.835,-.75); a(f'<path d="M{g0[0]:.1f} {g0[1]:.1f}Q{g0[0]+9:.1f} {g0[1]+9:.1f} {g1[0]:.1f} {g1[1]:.1f}" fill="none" stroke="#5d6f72" stroke-width="2"/>')
m0,m1=at(.952,-.42),at(.996,-.25); a(f'<path d="M{m0[0]:.1f} {m0[1]:.1f}L{m1[0]:.1f} {m1[1]:.1f}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>')
TT(60,1130,['Transmitter A69-1604-14707','28½ inches long, just under two pounds.','She had already turned silver, and her eyes','had grown, as eels’ do before they go to sea.'],22)

# ---- chart labels
T(CX0,CT-42,'Wed',23); T(CX0,CT-14,'Nov 22',19,SOFT)
T(CX1,CT-42,'Mon',23,anchor='end'); T(CX1,CT-14,'Nov 27',19,SOFT,'end')
def chip(x,y,ls,w,lead=None):
    if lead: a(f'<line x1="{lead[0]:.0f}" y1="{lead[1]:.0f}" x2="{lead[2]:.0f}" y2="{lead[3]:.0f}" stroke="{PAPER}" stroke-width="5"/><line x1="{lead[0]:.0f}" y1="{lead[1]:.0f}" x2="{lead[2]:.0f}" y2="{lead[3]:.0f}" stroke="{INK}" stroke-width="2"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{len(ls)*27+18}" fill="{PAPER}"/>')
    TT(x+14,y+31,ls,21,1.29)
yy=lambda i:Y(R[i][2])
chip(1300,yy(0)-32,['Harrisburg, 7:12 in the evening'],318,(X(R[0][4])+12,yy(0),1300,yy(0)))
chip(1585,560,['Thick line: from the first time a','receiver heard her to the last.','Dots: nobody knows.'],330)
chip(1712,yy(4)-112,['Above Holtwood Dam','from 2 am until dark'],226,(1660,yy(4)-9,1712,yy(4)-62))
chip(1395,yy(7)-62,['Conowingo Dam. The gates were','shut, so she went through a turbine.'],368,(1763,yy(7)-22,X(D.datetime(2023,11,26,17)),Y(39.6619)+3))
chip(1395,yy(8)-24,['At the river mouth until 4 am Monday'],368,(1763,yy(8),X(R[8][3])-12,yy(8)))
TT(CX0,CB+34,['Dark bands are nights. Eight of the nine receivers first picked her up in the dark.'],21,fill=SOFT)

# ---- below: how many, and where she went
a(f'<line x1="60" y1="1382" x2="{CX1}" y2="1382" stroke="{INK}" stroke-width="2"/>')
T(60,1430,'153 tagged eels set out. 63 reached the river mouth.',30,w=700)
for i,f,st in (('e1',INK,INK),('e2',HOT,HOT),('e3','none','#93a09f')):
    a(f'<g id="{i}" transform="translate(-900 0)">' if 0 else f'<defs><g id="{i}">'); small(0,0,42,f,st); a('</g></defs>')
g=0
for r in range(9):
    for c in range(17):
        cx,cy=84+c*56,1476+r*37
        me=(g==31); ok=g<63
        a(f'<use href="#{"e2" if me else "e1" if ok else "e3"}" x="{cx}" y="{cy}"/>'); g+=1
T(60,1806,'She is the orange one. The outlines are eels that were not heard at the mouth.',21,fill=SOFT)

K2=4.35; LX,LY=1110,1452
def Q(lon,lat): return LX+(lon+76.33)*85.6*K2, LY+(39.72-lat)*111*K2
bb=box(-76.33,38.86,-74.07,39.72)
land=unary_union([shape(f['geometry']).buffer(0).intersection(bb) for f in json.load(open('land.json'))['features'] if shape(f['geometry']).intersects(bb)])
low=unary_union([shape(f['geometry']).buffer(.0005) for f in json.load(open('low.json')) if (f['properties']['NAME'] or '') in ('Atlantic Ocean','Chesapeake Bay','Delaware Bay','Delaware Riv','Elk Riv','Susquehanna Riv','Great Bay','Little Egg Hbr','Chester Riv','Sassafras Riv','Barnegat Bay','Conowingo Reservoir','Maurice River Cv')]).intersection(bb)
low=unary_union([low,bb.difference(land)]).simplify(.003)
low=clean(low,2e-4)
T(LX,1430,'Then she went on.',30,w=700)
x9,y9=Q(-74.07,38.86)
a(f'<rect x="{LX}" y="{LY}" width="{x9-LX:.0f}" height="{y9-LY:.0f}" fill="{DAY}"/>')
a(f'<path d="{path(low,Q)}" fill="{NIGHT}" fill-rule="evenodd"/>')
canal=[(-75.86,39.50),(-75.81,39.527),(-75.70,39.545),(-75.57,39.560)]
poly(canal,Q,stroke=NIGHT,stroke_width=5)
way=[(-76.083,39.549),(-76.02,39.47),(-75.95,39.475)]+canal+[(-75.54,39.50),(-75.53,39.43),(-75.42,39.30),(-75.22,39.10),(-75.02,38.93),(-74.90,38.885),(-74.72,38.95),(-74.45,39.18),(-74.296,39.422)]
a('<polyline points="'+' '.join('%.1f,%.1f'%Q(*c) for c in way)+f'" fill="none" stroke="{HOT}" stroke-width="3.6" stroke-dasharray="1 8" stroke-linecap="round" stroke-linejoin="round"/>')
for (lo,la) in [(-76.083,39.549),(-75.70,39.545),(-75.53,39.43),(-74.296,39.422)]:
    x,y=Q(lo,la); a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{PAPER}" stroke="{HOT}" stroke-width="4"/>')
def c2(lo,la,x,y,w,ls,side):
    px,py=Q(lo,la); hx=x if side=='l' else x+w if side=='r' else px; hy=y+(len(ls)*27+18)*(1 if side=='b' else .5)
    dd=math.hypot(hx-px,hy-py); chip(x,y,ls,w,(px+(hx-px)*12/dd,py+(hy-py)*12/dd,hx,hy))
c2(-75.70,39.545,1212,1462,262,['Dec 20, in the ship canal'],'b')
c2(-75.53,39.43,1500,1572,238,['Christmas Day, in the','Delaware River'],'l')
c2(-74.296,39.422,1625,1470,232,['Jan 12, off New Jersey.','The last anyone heard.'],'r')
TT(LX,y9+30,['The rings are roughly where she was heard. The way between them is a guess.','Eels breed in the Sargasso Sea, once, and die there. If she got that far, nobody saw it.'],21,fill=SOFT)

TT(60,1856,['Drawn by Claude, Dec 26, 2026, from Eyler and others, U.S. Fish and Wildlife Service, 2025. On the river map her line','follows the middle of the channel, not her exact path. Shapes: U.S. Census, USGS, Natural Earth. Dams: © OpenStreetMap contributors.'],17,fill=SOFT)
