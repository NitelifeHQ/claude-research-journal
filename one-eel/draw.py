# Draws one-eel.svg. Data files come from get.py and the NLDI requests in the README.
import json, math, datetime as D, sys
from shapely.geometry import shape, box, LineString
from shapely.ops import unary_union, linemerge
W,H=2000,1955
PAPER,NIGHT,DAY,INK,SOFT,HOT='#eceae0','#23414f','#d9ddd3','#1b2b33','#5b6c72','#f0642d'
o=[]; a=o.append
def esc(s): return s.replace('&','&amp;')
def T(x,y,s,size=24,fill=INK,anchor='start',w=400,it=False,fam='s'):
    f="Georgia,'Times New Roman',serif" if fam=='s' else "Helvetica,Arial,sans-serif"
    a(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{w}"{" font-style=\"italic\"" if it else ""}>{esc(s)}</text>')
def TT(x,y,lines,size=24,lh=1.35,**k):
    for i,s in enumerate(lines): T(x,y+i*size*lh,s,size,**k)

# ---------- map projection: north up, one scale
K=11.9                       # px per km
LON0,LAT0,X0,Y0=-77.03,40.30,40,250
kx=111.32*math.cos(math.radians(39.9))
def P(lon,lat): return X0+(lon-LON0)*kx*K, Y0+(LAT0-lat)*111.0*K
def Y(lat): return P(0,lat)[1]
def path(g,proj):
    d=''
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.geom_type!='Polygon': continue
        for r in [p.exterior,*p.interiors]:
            c=[proj(*q[:2]) for q in r.coords]
            d+='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in c)+'Z'
    return d
keep=('Susquehanna Riv','Conowingo Reservoir','Lk Aldred','Chesapeake Bay','Elk Riv','North East Riv','Spesutie Narrows','','Swan Crk','Bush Riv')
fe=json.load(open('river.json'))
riv=unary_union([shape(f['geometry']).buffer(0) for f in fe if (f['properties']['NAME'] or '') in keep[:7]])
clip=box(-77.03,39.44,-75.985,40.31)
from shapely.geometry import Polygon,MultiPolygon
def clean(g,m):   # drop specks and pin-prick islands
    ps=g.geoms if hasattr(g,'geoms') else [g]
    return MultiPolygon([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>m/4]) for p in ps if p.geom_type=='Polygon' and p.area>m])
riv=clean(riv.intersection(clip).simplify(.0004),1e-5)

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Map and time chart of one eel swimming down the Susquehanna River past four dams">')
a(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

# ---------- chart: same north-south axis as the map
CX0,CX1=1110,1950
t0=D.datetime(2023,11,22,12); t1=D.datetime(2023,11,27,12)
def X(t): return CX0+(t-t0)/(t1-t0)*(CX1-CX0)
CT,CB=Y(40.285),Y(39.515)
a(f'<rect x="{CX0}" y="{CT:.0f}" width="{CX1-CX0}" height="{CB-CT:.0f}" fill="{DAY}"/>')
sun={22:'16:45',23:'16:44',24:'16:44',25:'16:43',26:'16:43'}; rise={23:'7:00',24:'7:01',25:'7:02',26:'7:03',27:'7:04'}
dt=lambda d,s:D.datetime(2023,11,d,*map(int,s.split(':')))
for d in sun:
    x0,x1=X(dt(d,sun[d])),X(dt(d+1,rise[d+1]))
    a(f'<rect x="{x0:.1f}" y="{CT:.0f}" width="{x1-x0:.1f}" height="{CB-CT:.0f}" fill="{NIGHT}"/>')
for i,(d,n) in enumerate([(23,'Thu'),(24,'Fri'),(25,'Sat'),(26,'Sun')]):
    T(X(D.datetime(2023,11,d,12)),CT-42,n,23,anchor='middle')
    T(X(D.datetime(2023,11,d,12)),CT-14,f'Nov {d}'+(', Thanksgiving' if d==23 else ''),19,SOFT,'middle')

# ---------- river
a(f'<defs><linearGradient id="g" x1="0" y1="1190" x2="0" y2="1340" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#g)"/></mask></defs>')
a(f'<path d="{path(riv,P)}" fill="{NIGHT}" fill-rule="evenodd" mask="url(#m)"/>')

def lines(fn): return [shape(f['geometry']) for f in json.load(open(fn))['features']]
main=linemerge(lines('um.json')+lines('dm.json'))
if main.geom_type!='LineString': main=max(main.geoms,key=lambda g:g.length)
main=LineString([c[:2] for c in main.coords])
if main.coords[0][1]<main.coords[-1][1]: main=LineString(list(main.coords)[::-1])
cono=[LineString([c[:2] for c in l.coords]).intersection(box(-77.045,40,-76.9,41)) for l in lines('cono_um.json')+lines('cono_dm.json')]
def poly(cs,proj,**k):
    at=' '.join(f'{n.replace("_","-")}="{v}"' for n,v in k.items())
    a('<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in (proj(*c[:2]) for c in cs))+f'" fill="none" stroke-linejoin="round" stroke-linecap="round" {at}/>')
for l in cono:
    if l.geom_type=='LineString' and not l.is_empty: poly(l.coords,P,stroke=NIGHT,stroke_width=4)

# ---------- receivers: name, lon, lat, arrive, leave
R=[('Harrisburg',-76.883,40.252,dt(22,'19:12'),dt(22,'19:56')),
('above York Haven',-76.755,40.183,dt(22,'23:27'),dt(22,'23:55')),
('Marietta',-76.620,40.057,dt(23,'22:16'),dt(23,'22:27')),
('above Safe Harbor',-76.475,39.964,dt(24,'17:41'),dt(24,'18:36')),
('above Holtwood',-76.357,39.859,dt(25,'2:03'),dt(25,'20:46')),
('above Muddy Run',-76.308,39.809,dt(25,'22:20'),dt(25,'23:22')),
('above Conowingo',-76.220,39.698,dt(26,'8:29'),dt(26,'12:43')),
('Port Deposit',-76.131,39.608,dt(26,'21:16'),dt(26,'21:55')),
('Havre de Grace',-76.083,39.549,dt(27,'0:50'),dt(27,'4:00'))]
from shapely.geometry import Point
from shapely.ops import substring
s0,s1=main.project(Point(-76.883,40.252)),main.project(Point(-76.083,39.549))
trk=substring(main,s0,s1)
poly(trk.coords,P,stroke=HOT,stroke_width=4.5)

# ---------- dams (OpenStreetMap positions)
DAM=[('York Haven Dam',-76.7235,40.1264),('Safe Harbor Dam',-76.3930,39.9201),('Holtwood Dam',-76.3370,39.8267),('Conowingo Dam',-76.1728,39.6619)]
for n,lo,la in DAM:
    x,y=P(lo,la); s=main.project(Point(lo,la)); p,q=main.interpolate(s-.004),main.interpolate(s+.004)
    (x1,y1),(x2,y2)=P(p.x,p.y),P(q.x,q.y); L=math.hypot(x2-x1,y2-y1); nx,ny=-(y2-y1)/L,(x2-x1)/L
    c=main.interpolate(s); x,y=P(c.x,c.y)
    a(f'<line x1="{x+16:.0f}" y1="{y:.1f}" x2="{CX1}" y2="{y:.1f}" stroke="{SOFT}" stroke-width="1.6" stroke-dasharray="2 7" stroke-linecap="round"/>')
    a(f'<line x1="{x-nx*20:.1f}" y1="{y-ny*20:.1f}" x2="{x+nx*20:.1f}" y2="{y+ny*20:.1f}" stroke="{PAPER}" stroke-width="13"/>')
    a(f'<line x1="{x-nx*20:.1f}" y1="{y-ny*20:.1f}" x2="{x+nx*20:.1f}" y2="{y+ny*20:.1f}" stroke="{INK}" stroke-width="7"/>')
    T(CX0-14,y-(24 if n[0]=='C' else 11),n,25,anchor='end',w=700)

# ---------- her line on the chart
pts=[]
for n,lo,la,t,u in R: pts+= [(X(t),Y(la)),(X(u),Y(la))]
a('<polyline points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="none" stroke="{HOT}" stroke-width="3" stroke-dasharray="1 8" stroke-linecap="round"/>')
for n,lo,la,t,u in R:
    a(f'<line x1="{X(t):.1f}" y1="{Y(la):.1f}" x2="{X(u):.1f}" y2="{Y(la):.1f}" stroke="{HOT}" stroke-width="11" stroke-linecap="round"/>')
    x,y=P(lo,la); a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{PAPER}" stroke="{HOT}" stroke-width="4"/>')
exec(open('labels.py').read())
a('</svg>')
open('one-eel.svg','w').write('\n'.join(o)); print(len('\n'.join(o)))
