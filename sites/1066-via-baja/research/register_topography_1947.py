from pathlib import Path
from pypdf import PdfReader
from pyproj import Transformer,CRS
from PIL import Image
import json,base64
p=Path('sites/1066-via-baja');r=p/'research'
pdf=PdfReader(r/'briones-1947.pdf').pages[0]; lgi=pdf['/LGIDict'][0];ctm=list(map(float,lgi['/CTM']));im=Image.open(r/'briones-1947-full.jpg');scale=im.width/float(pdf.mediabox.width)
proj=CRS.from_proj4('+proj=poly +lon_0=-122.188 +lat_0=0 +x_0=0 +y_0=0 +datum=NAD27 +units=m +no_defs')
t=Transformer.from_crs(3857,proj,always_xy=True)
ring=json.loads((r/'county-parcel.json').read_text())['features'][0]['geometry']['rings'][0]
pts=[]
for x,y in ring:
 gx,gy=t.transform(x,y); px=(gx-ctm[4])/ctm[0];py=(gy-ctm[5])/ctm[3];pts.append((px*scale,(float(pdf.mediabox.height)-py)*scale))
cx=sum(x for x,y in pts)/len(pts);cy=sum(y for x,y in pts)/len(pts)
box=(max(0,int(cx-720)),int(cy-550),min(im.width,int(cx+300)),int(cy+550));crop=im.crop(box);crop.save(r/'topo-1947-crop.jpg')
b=base64.b64encode((r/'topo-1947-crop.jpg').read_bytes()).decode();points=' '.join(f'{x-box[0]:.2f},{y-box[1]:.2f}' for x,y in pts)
w,h=crop.size
(p/'assets/topography-1947-outlined.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>1947 USGS topographic map, approximate present parcel in red</title><image width="{w}" height="{h}" href="data:image/jpeg;base64,{b}"/><polygon points="{points}" stroke="#e00000" fill="none" stroke-width="4"/><rect x="15" y="15" width="770" height="74" fill="white"/><text x="30" y="45" font-family="sans-serif" font-size="24">USGS Briones Valley · 1947 map</text><text x="30" y="74" font-family="sans-serif" font-size="20">Red: approximate present lot · not a historical boundary survey</text></svg>')
(r/'TOPO_REGISTRATION_1947.json').write_text(json.dumps(dict(projection=str(proj),ctm=ctm,imageSize=im.size,crop=box,outline=pts),indent=2)); print('Image',im.size,'parcelcenter',cx,cy,'crop',box)
