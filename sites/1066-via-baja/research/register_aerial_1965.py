"""Produce a documented approximate parcel overlay on a small source-photo crop.
Run with .local/via-baja-tools/bin/python from the repository root.
Uses saved affine fit and preserves original TIFF privately.
"""
from pathlib import Path
import base64, json
from PIL import Image
p=Path('sites/1066-via-baja')
r=json.loads((p/'research/aerial-1965-registration.json').read_text())
crop=(3100,2800,4100,3800)
im=Image.open(p/'research/aerial-CAS_65_130-4-58.tif').crop(crop).convert('RGB')
photo=p/'research/aerial-1965-public-crop.jpg';im.save(photo,quality=92)
points=[(2700+x*1700/1133-crop[0],2500+y*1800/1200-crop[1]) for x,y in r['lot_detail_pixels']]
encoded=base64.b64encode(photo.read_bytes()).decode()
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1060" viewBox="0 0 1000 1060" role="img" aria-labelledby="title desc"><title id="title">Via Baja, May 12, 1965</title><desc id="desc">Historical aerial detail with approximate present Lot 61 outlined in red. Manual registration from nearby road junctions; not a boundary survey.</desc><image width="1000" height="1000" href="data:image/jpeg;base64,{encoded}"/><polygon points="{' '.join(f'{x:.2f},{y:.2f}' for x,y in points)}" fill="none" stroke="#e21b23" stroke-width="4"/><rect y="1000" width="1000" height="60" fill="#fff"/><text x="20" y="1024" font-family="sans-serif" font-size="17">May 12, 1965 · CAS-65-130, frame 4-58 · Courtesy of UCSB Library Geospatial Collection</text><text x="20" y="1047" font-family="sans-serif" font-size="16" fill="#b01820">Red: approximate present lot · Manual registration; not a historical boundary survey</text></svg>'''
(p/'assets/aerial-1965-outlined.svg').write_text(svg)
r['public_crop_original_pixels']=crop;r['public_polygon_pixels']=points
(p/'research/aerial-1965-registration.json').write_text(json.dumps(r,indent=2))
