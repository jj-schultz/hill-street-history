"""Build an educational rancho context map; run with .local/via-baja-tools/bin/python."""
from pathlib import Path
import base64,json,math
from PIL import Image
from pypdf import PdfReader
from pyproj import CRS,Transformer
root=Path('sites/1066-via-baja'); r=root/'research'
grant_data=json.loads((r/'nahc-acalanes-boundary.json').read_text())
assert len(grant_data['features'])==1
rings=grant_data['features'][0]['geometry']['rings'];assert len(rings)==1
grant=rings[0]
county=json.loads((r/'county-parcel.json').read_text())['features'][0]
assert county['attributes']['APN']=='244052006'
to_ll=Transformer.from_crs(3857,4326,always_xy=True)
lot=[to_ll.transform(*p)for p in county['geometry']['rings'][0]]
def inside(p,ring):
 x,y=p;hit=False
 for (x1,y1),(x2,y2)in zip(ring,ring[1:]):
  if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1:hit=not hit
 return hit
def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def intersects(a,b,c,d):return cross(a,b,c)*cross(a,b,d)<0 and cross(c,d,a)*cross(c,d,b)<0
assert all(inside(p,grant)for p in lot)
assert not any(intersects(a,b,c,d)for a,b in zip(lot,lot[1:])for c,d in zip(grant,grant[1:]))
utm=Transformer.from_crs(4326,32610,always_xy=True)
gm=[utm.transform(*p)for p in grant];lm=[utm.transform(*p)for p in lot]
def distance(p,a,b):
 v=(b[0]-a[0],b[1]-a[1]); t=max(0,min(1,((p[0]-a[0])*v[0]+(p[1]-a[1])*v[1])/(v[0]**2+v[1]**2)))
 return math.hypot(p[0]-a[0]-t*v[0],p[1]-a[1]-t*v[1])
margin=min(distance(p,a,b)for p in lm for a,b in zip(gm,gm[1:]))
pdf=PdfReader(r/'concord-1897.pdf').pages[0];ctm=list(map(float,pdf['/LGIDict'][0]['/CTM']))
im=Image.open(r/'concord-1897-full.jpg');factor=im.width/float(pdf.mediabox.width)
proj=CRS.from_proj4('+proj=poly +lon_0=-122.125 +lat_0=0 +x_0=0 +y_0=0 +datum=NAD27 +units=m +no_defs')
t=Transformer.from_crs(4326,proj,always_xy=True)
def pixel(p):
 x,y=t.transform(*p);return ((x-ctm[4])/ctm[0]*factor,(float(pdf.mediabox.height)-(y-ctm[5])/ctm[3])*factor)
gp=list(map(pixel,grant));lp=list(map(pixel,lot))
box=(math.floor(min(x for x,y in gp)-180),math.floor(min(y for x,y in gp)-180),math.ceil(max(x for x,y in gp)+180),math.ceil(max(y for x,y in gp)+180))
assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
crop=im.crop(box);crop.save(r/'rancho-context-base-1897.jpg',quality=93)
w,h=crop.size;header=100;footer=62
enc=base64.b64encode((r/'rancho-context-base-1897.jpg').read_bytes()).decode()
def points(ps):return ' '.join(f'{x-box[0]:.2f},{y-box[1]+header:.2f}'for x,y in ps)
cx=sum(x for x,y in lp[:-1])/len(lp[:-1])-box[0];cy=sum(y for x,y in lp[:-1])/len(lp[:-1])-box[1]+header
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h+header+footer}" viewBox="0 0 {w} {h+header+footer}">
<title>Rancho Acalanes regional context with the approximate modern Via Baja lot outlined in red</title>
<desc>Educational NAHC grant boundary in gold over an 1897 USGS base. Modern county parcel in red. Generalized historic context, not a boundary survey or a map of earlier buildings.</desc>
<rect width="100%" height="100%" fill="#f4f0e5"/>
<text x="24" y="38" font-family="Georgia,serif" font-size="30" fill="#29271f">Rancho Acalanes</text>
<text x="24" y="75" font-family="sans-serif" font-size="20">Red: modern Via Baja lot · Gold: mapped grant context</text>
<image x="0" y="{header}" width="{w}" height="{h}" href="data:image/jpeg;base64,{enc}"/>
<polygon points="{points(gp)}" fill="#b67918" fill-opacity="0.11" stroke="#976014" stroke-width="3" stroke-dasharray="10 6"/>
<polygon points="{points(lp)}" fill="none" stroke="white" stroke-width="6"/>
<polygon points="{points(lp)}" fill="none" stroke="#e00000" stroke-width="3"/>
<path d="M {cx+12:.2f} {cy-10:.2f} L {cx+55:.2f} {cy-65:.2f} L {cx+255:.2f} {cy-65:.2f}" stroke="#b40000" stroke-width="2" fill="none"/>
<rect x="{cx+48:.2f}" y="{cy-106:.2f}" width="230" height="36" fill="#fffdf6" fill-opacity="0.96"/>
<text x="{cx+60:.2f}" y="{cy-80:.2f}" font-family="sans-serif" font-size="23" fill="#a00000">1066 Via Baja</text>
<text x="24" y="{h+header+28}" font-family="sans-serif" font-size="18">1897 USGS base · NAHC educational boundary · Modern county lot</text>
<text x="24" y="{h+header+51}" font-family="sans-serif" font-size="17">Approximate overlay · Generalized rancho outline · Not a boundary survey</text>
</svg>'''
(root/'assets/rancho-context-outlined.svg').write_text(svg)
result={'purpose':'Educational regional context; no 1857 scan registration','grant_source':'https://gis.cnra.ca.gov/arcgis/rest/services/NAHC/Land_Grants/MapServer/0','grant_attributes':grant_data['features'][0]['attributes'],'base':'USGS Concord November 1897, surveyed 1893–94','projection':str(proj),'ctm':ctm,'image_size':im.size,'crop':box,'grant_outline_pixels':gp,'county_lot_pixels':lp,'county_lot_wholly_inside_contextual_polygon':True,'minimum_contextual_boundary_distance_m':margin,'limitations':'NAHC educational/display-only outline, not legal/policy boundary proof. Numerical containment is only a check against this dataset, not a survey.'}
(r/'RANCHO_CONTEXT_REGISTRATION.json').write_text(json.dumps(result,indent=2))
print('Map',w,h+header+footer,'county lot inside contextual polygon; minimum mapped margin',round(margin),'m')
