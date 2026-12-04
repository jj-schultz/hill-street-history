"""Render published USGS geological data over the georeferenced 1959 USGS base.
Run from repository root with .local/via-baja-tools/bin/python.
"""
from pathlib import Path
import json, base64, collections
import numpy as np
from pyproj import Transformer, CRS
from PIL import Image
R=Path('sites/1066-via-baja/research'); A=R.parent/'assets'
lines=(R/'geology-bv-geol.e00').read_text().splitlines()
i=lines.index('ARC  2')+1; arcs=[]
while True:
    h=list(map(int,lines[i].split())); i+=1
    if h[0]==-1: break
    n=h[6]; values=[]
    for _ in range((n+1)//2):
        values.extend(map(float,lines[i].split())); i+=1
    assert len(values)==n*2
    arcs.append(dict(id=h[0],start=h[2],end=h[3],left=h[4],right=h[5],points=list(zip(values[::2],values[1::2]))))
pat=next(i for i,s in enumerate(lines) if s.startswith('BV_SP-PY.PAT ') and 'XX' in s)
count=int(lines[pat].split()[-1]); units={}
for n in range(count):
    line=lines[pat+6+n*2]; units[int(line[28:39])]=line[50:].strip()
# Source explicitly specifies NAD27 State Plane zone 3326, metres.
# EPSG:26743 is the same California III system in US survey feet.
to_sp=Transformer.from_crs(3857,26743,always_xy=True)
ft_to_m=1200/3937
parcel=json.loads((R/'county-parcel.json').read_text())['features'][0]
assert parcel['attributes']['APN']=='244052006'
ring=parcel['geometry']['rings'][0]
sp_ring=[tuple(v*ft_to_m for v in to_sp.transform(*p)) for p in ring]
def containing(point):
    x,y=point; parity=collections.Counter()
    for arc in arcs:
        if arc['left']==arc['right']: continue
        for (x1,y1),(x2,y2) in zip(arc['points'],arc['points'][1:]):
            if (y1>y)!=(y2>y) and x1+(y-y1)*(x2-x1)/(y2-y1)>x:
                parity[arc['left']]+=1; parity[arc['right']]+=1
    return [p for p,n in parity.items() if n%2 and p!=1]
checks=[containing(p) for p in sp_ring]
assert all(c==[342] for c in checks) and units[342]=='Tus'
# Prove the complete parcel lies in the source polygon, not only its vertices.
center=np.mean(np.array(sp_ring[:-1]),axis=0)
radius=float(np.max(np.linalg.norm(np.array(sp_ring)-center,axis=1)))
boundary_distances=[]
for arc in arcs:
    if (arc['left']==342)==(arc['right']==342):continue
    for p0,p1 in zip(arc['points'],arc['points'][1:]):
        p0=np.array(p0);delta=np.array(p1)-p0;den=float(delta@delta)
        u=0 if den==0 else float(np.clip((center-p0)@delta/den,0,1))
        boundary_distances.append(float(np.linalg.norm(center-(p0+u*delta))))
nearest_boundary=min(boundary_distances)
assert containing(center)==[342] and nearest_boundary>radius
reg=json.loads((R/'TOPO_REGISTRATION.json').read_text()); ctm=reg['ctm']; box=reg['crop']; w,h=box[2]-box[0],box[3]-box[1]
# The already reviewed GeoPDF registration is in NAD27 polyconic metres.
poly=CRS.from_user_input(reg['projection'])
sp_crs=CRS.from_proj4('+proj=lcc +lat_1=38.43333333333333 +lat_2=37.06666666666667 +lat_0=36.5 +lon_0=-120.5 +x_0=609601.2192024384 +y_0=0 +datum=NAD27 +units=m +no_defs')
tr=Transformer.from_crs(sp_crs,poly,always_xy=True)
from pypdf import PdfReader
page=PdfReader(R/'briones-1959.pdf').pages[0]; scale=reg['imageSize'][0]/float(page.mediabox.width)
def pixels(points):
    x,y=tr.transform(*zip(*points)); return [((a-ctm[4])/ctm[0]*scale-box[0],(float(page.mediabox.height)-(b-ctm[5])/ctm[3])*scale-box[1]) for a,b in zip(x,y)]
def path(points): return 'M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in points)
# Preserve source line types; map boundaries are not geological features.
aat=next(i for i,s in enumerate(lines) if s.startswith('BV_SP-PY.AAT ') and 'XX' in s)
for arc in arcs:
    arc['line_type']=lines[aat+10+(arc['id']-1)*2].strip()
# Shade every polygon classified Tus, rather than only the containing polygon.
def polygon_rings(poly_id):
    edges=[]
    for arc in arcs:
        if (arc['left']==poly_id)==(arc['right']==poly_id):continue
        if arc['left']==poly_id: edges.append((arc['start'],arc['end'],arc['points']))
        else: edges.append((arc['end'],arc['start'],list(reversed(arc['points']))))
    result=[]
    while edges:
        start,end,points=edges.pop(0);pts=list(points)
        while end!=start:
            candidates=[j for j,e in enumerate(edges) if e[0]==end]
            assert candidates,('Unclosed polygon',poly_id,start,end)
            _,end,more=edges.pop(candidates[0]);pts.extend(more[1:])
        result.append(pts)
    return result
rings=[]
for poly_id,unit in units.items():
    if unit=='Tus':rings.extend(polygon_rings(poly_id))
line_paths=[]
for arc in arcs:
    typ=arc['line_type']
    if not typ.startswith(('contact','fault')):continue
    pts=pixels(arc['points']);xs,ys=zip(*pts)
    if max(xs)<0 or min(xs)>w or max(ys)<0 or min(ys)>h:continue
    color='#145a80' if typ.startswith('contact') else '#853472'
    dash='' if typ.endswith('certain') else ' stroke-dasharray="10 7"'
    line_paths.append(f'<path d="{path(pts)}" fill="none" stroke="white" stroke-width="5"/><path d="{path(pts)}" fill="none" stroke="{color}" stroke-width="2.5"{dash}/>')
lot=pixels(sp_ring)
# Independently compare the parcel transformation with the existing published registration.
expected=np.array(reg['outline'])-np.array(box[:2]); discrepancy=float(np.max(np.linalg.norm(np.array(lot)-expected,axis=1)))
assert discrepancy<0.1,discrepancy
background=base64.b64encode((R/'topo-1959-crop.jpg').read_bytes()).decode()
fill=' '.join(path(pixels(p))+' Z' for p in rings)
boundaries=' '.join(line_paths)
lot_path=path(lot)+' Z'
cx=sum(p[0] for p in lot)/len(lot);cy=sum(p[1]for p in lot)/len(lot)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>USGS geological map overlay: Via Baja lot in unit Tus, contacts and faults</title><defs><clipPath id="map"><rect width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#map)"><image width="{w}" height="{h}" href="data:image/jpeg;base64,{background}"/><path d="{fill}" fill="#efaf37" fill-opacity=".25" fill-rule="evenodd"/>{boundaries}<path d="{lot_path}" fill="none" stroke="#d00000" stroke-width="4"/><rect x="15" y="15" width="990" height="117" fill="white" fill-opacity=".95"/><g font-family="sans-serif" fill="#153e56"><text x="30" y="48" font-size="25">Geology mapped by USGS · 2000</text><text x="30" y="79" font-size="20">Blue: geological contacts · purple: mapped faults</text><text x="30" y="109" font-size="20">Orange: Tus · red: approximate modern lot · 1959 base</text></g><text x="{cx-135:.1f}" y="{cy-33:.1f}" font-family="sans-serif" font-size="29" font-weight="bold" stroke="white" stroke-width="6" paint-order="stroke" fill="#153e56">Tus</text></g></svg>'''
(A/'geology-2000-outlined.svg').write_text(svg)
(R/'geology-registration.json').write_text(json.dumps(dict(source='USGS MF2342 bv-geol.e00',projection='NAD27 California III, metres',source_arcs=len(arcs),source_polygons=count,parcel_APN='244052006',vertex_polygon_ids=checks,unit='Tus',polygon_id=342,parcel_radius_m=radius,nearest_source_polygon_boundary_m=nearest_boundary,shaded_Tus_polygon_rings=len(rings),source_line_types=sorted(set(a['line_type'] for a in arcs)),geopdf_check_max_pixel_difference=discrepancy,base_registration=reg),indent=2))
print('All parcel vertices in USGS polygon342 Tus; closed rings',len(rings),'parcel/base agreement',discrepancy,'px')
