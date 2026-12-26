import json,urllib.request,urllib.parse
B="https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/Hydro/MapServer/%d/query?"
def q(layer,bbox,where,off,fn):
    out=[];o=0
    while True:
        p=dict(where=where,geometry=",".join(map(str,bbox)),geometryType="esriGeometryEnvelope",inSR=4326,outSR=4326,spatialRel="esriSpatialRelIntersects",outFields="NAME,AREAWATER",maxAllowableOffset=off,f="geojson",resultOffset=o,resultRecordCount=500)
        d=json.load(urllib.request.urlopen(B%layer+urllib.parse.urlencode(p),timeout=120))
        out+=d['features'];o+=len(d['features'])
        if len(d['features'])<500:break
    json.dump(out,open(fn,'w'));print(fn,len(out))
q(1,(-77.1,39.42,-75.85,40.36),"AREAWATER>600000",.0003,"river.json")
q(1,(-76.7,38.3,-73.9,40.0),"AREAWATER>8000000",.003,"low.json")
