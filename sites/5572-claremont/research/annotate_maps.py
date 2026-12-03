"""Create code-native SVG parcel overlays, retaining original scans privately."""
from pathlib import Path
import base64,json,html,shutil
from PIL import Image
ROOT=Path(__file__).resolve().parent
ASSETS=ROOT.parent/'assets'
ORIGINALS=ROOT/'sources/public-map-originals'
ORIGINALS.mkdir(exist_ok=True)

def overlay(name,points,label,approximate=False,inset=False,inset_top=False):
    source=ORIGINALS/name
    if not source.exists():shutil.copy2(ASSETS/name,source)
    w,h=Image.open(source).size
    mime='image/png'if source.suffix=='.png'else'image/jpeg'
    uri='data:'+mime+';base64,'+base64.b64encode(source.read_bytes()).decode()
    pts=' '.join(f'{x:.2f},{y:.2f}'for x,y in points)
    center=[sum(p[i]for p in points[:-1])/len(points[:-1])for i in [0,1]]
    stroke=max(2.2,w/650)
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{html.escape(label)}</title><desc id="desc">Original historical map or aerial photograph with a red lot outline added for orientation. '+('Historical alignment is approximate.'if approximate else'The outline follows the property lines shown on this map.')+f'</desc><defs><image id="source" width="{w}" height="{h}" href="{uri}"/></defs><use href="#source"/>']
    parts+=[f'<polygon points="{pts}" fill="none" stroke="white" stroke-width="{stroke+2}" stroke-linejoin="round"/><polygon points="{pts}" fill="none" stroke="#d71920" stroke-width="{stroke}" stroke-linejoin="round"/>']
    if inset:
        box=min(w*.28,500);x=w-box-30;y=30 if inset_top else h-box-70;view=100
        parts+=[f'<rect x="{x-6}" y="{y-6}" width="{box+12}" height="{box+54}" fill="white" stroke="#555" stroke-width="2"/><svg x="{x}" y="{y}" width="{box}" height="{box}" viewBox="{center[0]-view/2} {center[1]-view/2} {view} {view}"><use href="#source"/><polygon points="{pts}" fill="none" stroke="white" stroke-width="1.6"/><polygon points="{pts}" fill="none" stroke="#d71920" stroke-width=".8"/></svg><text x="{x+10}" y="{y+box+30}" font-family="Arial,sans-serif" font-size="20" fill="#b51016">5572 lot · approximate alignment</text>']
        lx=min(w-500,center[0]+100);ly=max(45,center[1]-110)
        parts+=[f'<path d="M{center[0]} {center[1]} L{lx} {ly+8}" fill="none" stroke="#d71920" stroke-width="2"/><text x="{lx}" y="{ly}" fill="#b51016" stroke="white" stroke-width="5" paint-order="stroke" font-family="Arial,sans-serif" font-size="26">5572 lot (approx.)</text>']
    parts+=['</svg>']
    target=ASSETS/(Path(name).stem+'-outlined.svg');target.write_text(''.join(parts))
    return {'source':str(source.relative_to(ROOT.parent)),'output':str(target.relative_to(ROOT.parent)),'width':w,'height':h,'points':points,'approximate':approximate,'basis':label}

records=[]
for slug,source in [('rancho-full','peralta-ranchos-1857.jpg'),('rancho-detail','peralta-temescal-1857.jpg')]:
    pts=json.load(open(ROOT/'map-registration'/f'{slug}-outline.json'))['points']
    records.append(overlay(source,pts,'Modern county lot on 1857 map, aligned through City of Berkeley GIS',True,True))
# Current west 100-foot portion of original lot12, corroborated with assessor map.
records.append(overlay('claremont-oaks-1915.png',[[708,181],[943,181],[943,269],[708,269],[708,181]],'Approximate modern parcel within original Claremont Oaks lot 12',True))
# Tracing of the historical lot lines, not an asserted modern legal boundary.
p=[[164,385],[650,376],[650,588],[165,595],[164,385]]
records.append(overlay('sanborn-1950-house.jpg',p,'Lot around 5572 Claremont as drawn on the October 1950 Sanborn map'))
# Transfer identical tracing through the documented IIIF and block-crop geometry.
p2=[[(1056+x*.432-1090)*1000/1110,(338.4+y*.432-125)*1000/1110]for x,y in p]
records.append(overlay('sanborn-1950-block.jpg',p2,'Same 1950 lot tracing transferred to the block excerpt'))
for item in json.load(open(ROOT/'sources/map-outline-extra.json')):
    records.append(overlay(item['source'],item['points'],item['label'],item['approximate'],item['inset'],item.get('inset_top',False)))
(ROOT/'sources/map-outline-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
for rec in records:
    name=Path(rec['source']).name;new=Path(rec['output']).name
    for page in (ROOT.parent/'pages').glob('*.html'):
        s=page.read_text().replace('/assets/'+name,'/assets/'+new);page.write_text(s)
    # Keep unannotated map images outside the reviewed public output.
    (ASSETS/name).unlink(missing_ok=True)
shutil.copy2(ROOT/'terrain-parcel-preview.png',ASSETS/'terrain-parcel.png')
print('Created',len(records),'SVG overlays and copied the county-outlined terrain map.')
