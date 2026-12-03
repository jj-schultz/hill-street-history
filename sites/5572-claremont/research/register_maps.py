"""Register map copies and aerial frames; save measured fits for outline review."""
from pathlib import Path
import json
import numpy as np
from PIL import Image, ImageDraw
from pyproj import Transformer
import cv2
ROOT=Path(__file__).resolve().parent
ASSETS=ROOT.parent/'assets'
OUT=ROOT/'map-registration'
OUT.mkdir(exist_ok=True)

def read(path,limit=3000):
    path=Path(path)
    if not path.exists() and path.parent==ASSETS:path=ROOT/'sources/public-map-originals'/path.name
    im=Image.open(path).convert('L');scale=min(1,limit/max(im.size))
    im=im.resize((round(im.width*scale),round(im.height*scale)))
    return cv2.createCLAHE(clipLimit=2,tileGridSize=(8,8)).apply(np.array(im)),scale

def transform(H,points):
    p=np.array(points,dtype=np.float64);q=np.c_[p,np.ones(len(p))]@H.T
    return (q[:,:2]/q[:,2:]).tolist()

def register(name,ref,target,ratio=.68):
    a,sa=read(ref);b,sb=read(target)
    sift=cv2.SIFT_create(nfeatures=18000)
    ka,da=sift.detectAndCompute(a,None);kb,db=sift.detectAndCompute(b,None)
    matcher=cv2.FlannBasedMatcher(dict(algorithm=1,trees=5),dict(checks=80))
    pairs=matcher.knnMatch(da,db,k=2)
    good=[x for x,y in pairs if x.distance<ratio*y.distance]
    print(name,'features',len(ka),len(kb),'matches',len(good),flush=True)
    if len(good)<12:raise RuntimeError('Too few plausible correspondences')
    p=np.float32([ka[x.queryIdx].pt for x in good]);q=np.float32([kb[x.trainIdx].pt for x in good])
    H,mask=cv2.findHomography(p,q,cv2.RANSAC,3,maxIters=10000,confidence=.999)
    keep=mask[:,0].astype(bool);p,q=p[keep],q[keep]
    if len(p)<12:raise RuntimeError('Too few robust inliers')
    if min(len(np.unique(np.round(p),axis=0)),len(np.unique(np.round(q),axis=0)))<12:raise RuntimeError('Degenerate fit: too few distinct landmark locations')
    order=np.random.default_rng(17).permutation(len(p));nt=max(4,round(.8*len(p)))
    train,test=order[:nt],order[nt:]
    Hcheck,_=cv2.findHomography(p[train],q[train],0)
    err=np.linalg.norm(np.array(transform(Hcheck,p[test]))-q[test],axis=1)/sb
    H,_=cv2.findHomography(p,q,0)
    H=np.diag([1/sb,1/sb,1])@H@np.diag([sa,sa,1])
    result={'name':name,'reference':str(ref),'target':str(target),'matches':len(good),'inliers':len(p),'holdout_count':len(test),'holdout_median_target_pixels':float(np.median(err)),'holdout_95pct_target_pixels':float(np.percentile(err,95)),'H_native':H.tolist(),'inlier_reference_pixels':(p/sa).tolist(),'inlier_target_pixels':(q/sb).tolist()}
    (OUT/(name+'.json')).write_text(json.dumps(result,indent=2))
    print(name,{k:result[k]for k in ['inliers','holdout_count','holdout_median_target_pixels','holdout_95pct_target_pixels']},flush=True)
    cv2.imwrite(str(OUT/(name+'-matches.jpg')),cv2.drawMatches(a,ka,b,kb,[good[i]for i,v in enumerate(keep)if v][:100],None))
    return H

def geographic_pixels(export,coords,width,height):
    e=json.load(open(export))['extent'];epsg=e['spatialReference'].get('latestWkid',e['spatialReference']['wkid'])
    if epsg==102100:epsg=3857
    t=Transformer.from_crs(4326,epsg,always_xy=True)
    return [[(t.transform(lon,lat)[0]-e['xmin'])/(e['xmax']-e['xmin'])*width,(e['ymax']-t.transform(lon,lat)[1])/(e['ymax']-e['ymin'])*height]for lon,lat in coords]

def preview(name,path,points):
    path=Path(path)
    if not path.exists() and path.parent==ASSETS:path=ROOT/'sources/public-map-originals'/path.name
    im=Image.open(path).convert('RGB');d=ImageDraw.Draw(im);p=[tuple(x)for x in points]
    d.line(p,fill='white',width=max(5,round(im.width/300)),joint='curve');d.line(p,fill='red',width=max(3,round(im.width/500)),joint='curve')
    scale=min(1,1600/max(im.size));im.resize((round(im.width*scale),round(im.height*scale))).save(OUT/(name+'-outline.jpg'))
    (OUT/(name+'-outline.json')).write_text(json.dumps({'source':str(path),'points':points},indent=2))
    print(name,'parcel',points,flush=True)

if __name__=='__main__':
    import sys
    ring=json.load(open(ROOT/'sources/county-parcel.json'))['features'][0]['geometry']['rings'][0]
    if sys.argv[1]=='rancho':
        ref=ROOT/'sources/berkeley-1857-georeferenced.png'
        H=register('rancho-georef-to-county',ref,ASSETS/'peralta-ranchos-1857.jpg')
        p=geographic_pixels(ROOT/'sources/berkeley-1857-georeference.json',ring,1500,1600)
        p=transform(H,p);preview('rancho-full',ASSETS/'peralta-ranchos-1857.jpg',p)
        H2=register('rancho-full-to-detail',ASSETS/'peralta-ranchos-1857.jpg',ASSETS/'peralta-temescal-1857.jpg')
        preview('rancho-detail',ASSETS/'peralta-temescal-1857.jpg',transform(H2,p))
    if sys.argv[1]=='aerial':
        ref=ROOT/'sources/modern-aerial-registration-reference.jpg';target=ROOT/'sources/aerial-1965-cas65130-6191.tif'
        H=register('modern-to-1965',ref,target,.72)
        p=geographic_pixels(ROOT/'sources/modern-imagery-georeference.json',ring,1000,1000);p=transform(H,p)
        preview('aerial-1965',target,p)
        H2=register('1965-to-1931',target,ROOT/'sources/aerial-1931-c1820-z1.jpg',.72)
        preview('aerial-1931',ROOT/'sources/aerial-1931-c1820-z1.jpg',transform(H2,p))
