"""Round-2 own-clip corrections from pixels; no overlap/model-review mutation.

Requires the explicitly approved external OpenCV runtime. This is self-review,
not the independent QC2 assignment. Ambiguous curb convention stays on Hold.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import subprocess
import cv2
import numpy as np
from refine_private import shape,lerp

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'data/qa_round2';OUT.mkdir(exist_ok=True)

def frames(clip):
    cap=cv2.VideoCapture(str(ROOT/f'data/clips/clip_{clip}.mp4'));ims=[]
    while True:
        ok,im=cap.read()
        if not ok:break
        ims.append(im)
    cap.release();assert len(ims)==50
    return ims

def points(s):
    return np.array([[float(v) for v in p.split(',')] for p in s.get('points').split(';')])

def paint_line(im,guide,left=55,right=55,minimum_value=145):
    """Fit observed paint in a narrow, visually selected corridor; no zero-QC goal."""
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);pts=[]
    coef=np.polyfit(guide[:,1],guide[:,0],1)
    ylo=max(450,int(min(guide[:,1])));yhi=min(680,int(max(guide[:,1])))
    for y in range(ylo,yhi+1,3):
        pred=float(np.polyval(coef,y));lo=max(0,int(pred)-left);hi=min(1279,int(pred)+right)
        if hi<=lo:continue
        row=hsv[y,lo:hi+1];hit=np.where((row[:,1]<75)&(row[:,2]>minimum_value))[0]
        runs=np.split(hit,np.where(np.diff(hit)>1)[0]+1)
        runs=[r for r in runs if 3<=len(r)<=45]
        if runs:
            r=min(runs,key=lambda r:abs(float(r.mean())+lo-pred))
            pts.append([float(r.mean())+lo,y])
    if len(pts)<12:return guide,False
    p=np.array(pts);best=None
    for a in range(0,len(p),3):
        for b in range(a+8,len(p),5):
            if abs(p[b,1]-p[a,1])<50:continue
            c=np.polyfit(p[[a,b],1],p[[a,b],0],1);inside=abs(p[:,0]-np.polyval(c,p[:,1]))<7
            if best is None or inside.sum()>best.sum():best=inside
    if best is None or best.sum()<12:return guide,False
    c=np.polyfit(p[best,1],p[best,0],1)
    ys=np.linspace(guide[0,1],guide[-1,1],9)
    return np.c_[np.clip(np.polyval(c,ys),0,1279),ys],True

def polygon(im,roi):
    x1,y1,x2,y2=[int(v) for v in roi];x1=max(0,x1);x2=min(1280,x2);y1=max(0,y1);y2=min(720,y2)
    crop=im[y1:y2,x1:x2];hsv=cv2.cvtColor(crop,cv2.COLOR_BGR2HSV)
    gray=cv2.cvtColor(crop,cv2.COLOR_BGR2GRAY)
    threshold,_=cv2.threshold(gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    mask=((gray>max(80,threshold))&(hsv[:,:,1]<95)).astype(np.uint8)*255
    cc,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cc=[c for c in cc if cv2.contourArea(c)>25]
    if not cc:raise ValueError(f'No arrow silhouette in observed ROI {roi}')
    c=max(cc,key=cv2.contourArea);p=cv2.approxPolyDP(c,.005*cv2.arcLength(c,True),True).reshape(-1,2).astype(float)
    p+=np.array([x1,y1]);start=np.lexsort((p[:,0],p[:,1]))[0];p=np.roll(p,-start,axis=0)
    # Stable traversal and 28 perimeter samples avoid sampled-frame holes in CVAT.
    closed=np.vstack([p,p[0]]);length=np.linalg.norm(np.diff(closed,axis=0),axis=1)
    cumulative=np.r_[0,np.cumsum(length)];ss=np.linspace(0,cumulative[-1],28,endpoint=False)
    return np.c_[np.interp(ss,cumulative,closed[:,0]),np.interp(ss,cumulative,closed[:,1])]

def main():
    evidence=[]
    for clip in ['226','357']:
        baseline=OUT/f'baseline_{clip}.xml'
        if not baseline.exists():
            baseline.write_bytes(subprocess.run(['git','show',f'e52fb77:work/hieu/exports_review/N99_clip_{clip}_hieu.xml'],cwd=ROOT,capture_output=True,check=True).stdout)
        tree=ET.parse(baseline);root=tree.getroot();ts={int(t.get('id')):t for t in root.findall('track')};ims=frames(clip)
        if clip=='226':
            # Paint center, not an interpolated line across the vertical curb face.
            t=ts[2]
            guides={0:[940,719,818,530],5:[1060,719,855,540],10:[1125,719,883,550],15:[1060,719,900,580],20:[965,719,911,615],25:[1010,719,1001,620],30:[1140,719,1170,643],33:[1240,719,1275,683]}
            for s in t:
                f=int(s.get('frame'))
                if s.get('outside')=='1':continue
                if f>=13:
                    s.set('outside','1')
                    continue
                guide=lerp(guides,f).reshape(2,2)
                p,ok=paint_line(ims[f],guide,35,25,175)
                s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in p))
                evidence.append((clip,'lane',f,ok))
        else:
            fitted={}
            for s in ts[0]:
                f=int(s.get('frame'));p,ok=paint_line(ims[f],points(s))
                if ok and f>=30:
                    fitted[f]=np.polyfit(p[:,1],p[:,0],1)
                    s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in p))
                evidence.append((clip,'left_lane',f,ok))
            # Same prohibition board remains visible for two more frames.
            t=ts[3]
            for s in list(t):
                if int(s.get('frame'))>=15:t.remove(s)
            for f,box in {15:[1080,92,1176,194],16:[1230,0,1279,106]}.items():shape(t,f,box,attrs={'group':'prohibitory'})
            shape(t,17,[1230,0,1279,106],outside=True,attrs={'group':'prohibitory'})
            # Rebuild first arrow from the visible paint and include its partial f8.
            t=ts[4];old={int(s.get('frame')):points(s) for s in t if s.get('outside')=='0'};t[:]=[]
            for f in range(9):
                if f<8:
                    p=old[f];roi=[p[:,0].min()-12,p[:,1].min()-12,p[:,0].max()+12,p[:,1].max()+12]
                else:roi=[860,600,995,678]
                if f==0:roi=[885,465,919,490]
                p=polygon(ims[f],roi);shape(t,f,p,'polygon',attrs={'direction':'straight'})
            shape(t,9,p,'polygon',outside=True,attrs={'direction':'straight'})
            # Tight observed ROIs exclude the bridge edge that fooled the first pass.
            specs={9:{36:[585,451,639,481],37:[578,473,624,509],38:[548,492,620,538],39:[500,524,588,585],40:[390,550,558,683],41:[275,620,495,679]},
                   10:{36:[777,460,818,486],37:[794,474,843,505],38:[820,490,890,535],39:[865,524,1010,588],40:[935,550,1192,685],41:[1080,620,1279,689]}}
            for i,rois in specs.items():
                t=ts[i];t[:]=[]
                for f,roi in rois.items():
                    p=polygon(ims[f],roi);shape(t,f,p,'polygon',attrs={'direction':'straight'})
                shape(t,42,p,'polygon',outside=True,attrs={'direction':'straight'})
        ET.indent(tree,space='  ');tree.write(OUT/f'N99_clip_{clip}_hieu.xml',encoding='utf-8',xml_declaration=True)
    import json
    (OUT/'paint_fit_evidence.json').write_text(json.dumps(evidence),encoding='utf-8')
    print('Saved two corrected drafts. Curb interpretation still requires explicit decision.')

if __name__=='__main__':main()
