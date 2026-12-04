"""Private-clip corrections from observed frames; Task-2 and overlap stay frozen.

Run with the separately approved OpenCV environment. Outputs remain review drafts.
"""
from pathlib import Path
import copy
import xml.etree.ElementTree as ET
import cv2
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'data/private_refined'
OUT.mkdir(exist_ok=True)

def lerp(keys,f):
    a=max((k for k in keys if k<=f),default=min(keys));b=min((k for k in keys if k>=f),default=max(keys))
    return np.array(keys[a]) if a==b else np.array(keys[a])+(np.array(keys[b])-keys[a])*(f-a)/(b-a)

def track(root,i,label):
    return ET.SubElement(root,'track',id=str(i),label=label,source='manual')

def shape(t,f,values,tag='box',outside=False,attrs=None,occluded=False):
    d=dict(frame=str(f),outside=str(int(outside)),occluded=str(int(occluded)),keyframe='1',z_order='0')
    if tag=='box':d.update({k:f'{v:.2f}' for k,v in zip(['xtl','ytl','xbr','ybr'],values)})
    else:d['points']=';'.join(f'{x:.2f},{y:.2f}' for x,y in np.array(values).reshape(-1,2))
    s=ET.SubElement(t,tag,**d)
    for k,v in (attrs or {}).items():ET.SubElement(s,'attribute',name=k).text=v
    return s

def fill_holes(t):
    observed={int(s.get('frame')):s for s in t if s.get('outside')=='0'}
    if not observed:return
    for f in range(min(observed),max(observed)+1):
        if f in observed:continue
        a=max(k for k in observed if k<f);b=min(k for k in observed if k>f)
        s=copy.deepcopy(observed[a]);s.set('frame',str(f));s.set('outside','0')
        if s.tag=='box':
            for k in ['xtl','ytl','xbr','ybr']:s.set(k,str(float(observed[a].get(k))+(float(observed[b].get(k))-float(observed[a].get(k)))*(f-a)/(b-a)))
        else:
            pa=np.array([[float(v) for v in p.split(',')] for p in observed[a].get('points').split(';')])
            pb=np.array([[float(v) for v in p.split(',')] for p in observed[b].get('points').split(';')])
            if pa.shape!=pb.shape:continue
            s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in pa+(pb-pa)*(f-a)/(b-a)))
        for old in list(t):
            if int(old.get('frame'))==f:t.remove(old)
        t.append(s)
    t[:]=sorted(t,key=lambda s:int(s.get('frame')))

def blue_box(im,center):
    cx,cy=center;x0=max(0,int(cx)-90);x1=min(1280,int(cx)+90);y0=max(0,int(cy)-40);y1=min(720,int(cy)+40)
    hsv=cv2.cvtColor(im[y0:y1,x0:x1],cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv,np.array([95,90,35]),np.array([140,255,255]))
    contours,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);found=[]
    for c in contours:
        x,y,w,h=cv2.boundingRect(c)
        if 8<=w<=65 and 8<=h<=65 and .55<w/h<1.8 and cv2.contourArea(c)>25:
            found.append(((x+x0+w/2-cx)**2+(y+y0+h/2-cy)**2,[x+x0-3,y+y0-3,x+x0+w+3,y+y0+h+3]))
    return [max(0,min(1280 if i%2==0 else 720,v)) for i,v in enumerate(min(found,key=lambda x:x[0])[1])] if found else None

def refine226():
    tree=ET.parse(ROOT/'work/hieu/exports_v0/N99_clip_226_hieu.xml');root=tree.getroot()
    ts={int(t.get('id')):t for t in root.findall('track')}
    # End the left boundary when traffic hides the intersection approach.
    for i in [1,3]:
        for s in list(ts[i]):
            if int(s.get('frame'))>18:ts[i].remove(s)
        end=copy.deepcopy(ts[i][-1]);end.set('frame','19');end.set('outside','1');ts[i].append(end)
    # The inside of the sidewalk follows the actual rounded corner, not a chord.
    keys={0:[930,719,870,650,835,590,818,540,813,525],10:[1160,719,1050,655,960,600,900,565,874,550],20:[1005,719,939,665,910,625,924,590,967,568],25:[1040,719,998,673,998,633,1025,602,1062,583],30:[1170,719,1122,687,1112,655,1140,628,1180,620],34:[1250,719,1220,696,1220,673,1250,651,1279,645]}
    ts[4][:]=[]
    for f in range(35):shape(ts[4],f,lerp(keys,f),'polyline')
    shape(ts[4],35,lerp(keys,34),'polyline',outside=True)
    cap=cv2.VideoCapture(str(ROOT/'data/clips/clip_226.mp4'));ims=[]
    while True:
        ok,im=cap.read()
        if not ok:break
        ims.append(im)
    cap.release()
    # Two physically different no-parking signs: near corner and far street.
    near=track(root,5,'traffic_sign')
    specs=[(ts[0],{35:[480,445],40:[352,431],44:[219,424],45:[170,422],46:[112,420],47:[42,417]},35,47),
           (near,{10:[1075,430],20:[1175,402],25:[1260,380]},10,25)]
    for t,keys,first,last in specs:
        t[:]=[];boxes={}
        for f in range(first,last+1):
            box=blue_box(ims[f],lerp(keys,f))
            if box is not None:boxes[f]=box;shape(t,f,box,attrs={'group':'prohibitory'})
        if boxes:
            fill_holes(t);shape(t,max(boxes)+1,boxes[max(boxes)],outside=True,attrs={'group':'prohibitory'})
    ET.indent(tree,space='  ');tree.write(OUT/'N99_clip_226_hieu.xml',encoding='utf-8',xml_declaration=True)

def refine357():
    tree=ET.parse(ROOT/'submission/prelabel/N99_clip_357_review.xml');root=tree.getroot()
    ts={int(t.get('id')):t for t in root.findall('track')}
    # Original unreviewed #10/export #5 is a dashed lane marking, not an arrow.
    root.remove(ts[5])
    for i in [3,4,6]:fill_holes(ts[i])
    # Keep point count/order stable; remove local paint-snapping zigzags.
    for i in [0,1,2]:
        for s in ts[i]:
            pts=np.array([[float(v) for v in p.split(',')] for p in s.get('points').split(';')])
            if len(pts)<3:continue
            coef=np.polyfit(pts[:,1],pts[:,0],1)
            ys=np.linspace(pts[0,1],pts[-1,1],9)
            s.set('points',';'.join(f'{np.polyval(coef,y):.2f},{y:.2f}' for y in ys))
    # Later center-lane guides drifted right; anchor to the visible dash centers.
    center={30:[700,640,720,450],35:[715,640,710,450],40:[765,650,710,450],45:[800,650,720,450],49:[825,650,735,450]}
    before=next(s for s in ts[1] if int(s.get('frame'))==25)
    bp=np.array([[float(v) for v in p.split(',')] for p in before.get('points').split(';')])
    bc=np.polyfit(bp[:,1],bp[:,0],1)
    center[25]=[np.polyval(bc,640),640,np.polyval(bc,450),450]
    for s in ts[1]:
        f=int(s.get('frame'))
        if f>=25:
            ends=lerp(center,f).reshape(2,2)
            pts=np.linspace(ends[0],ends[1],9)
            s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in pts))
    # Distinct stacked triangular warning signs, observed on the right.
    for i,keys in [(8,{18:[827,309,846,330],20:[834,301,856,323],23:[862,264,899,297],25:[922,213,974,265],26:[976,177,1040,234],27:[1074,100,1163,176]}),
                   (9,{18:[827,335,846,354],20:[834,330,856,351],23:[863,306,900,340],25:[923,272,975,324],26:[979,253,1046,306],27:[1078,198,1170,276]})]:
        t=track(root,i,'traffic_sign')
        for f in range(18,28):shape(t,f,lerp(keys,f),attrs={'group':'warning'})
        shape(t,28,lerp(keys,27),outside=True,attrs={'group':'warning'})
    # Two later arrows are separate paint objects; trace their white silhouettes.
    cap=cv2.VideoCapture(str(ROOT/'data/clips/clip_357.mp4'));ims=[]
    while True:
        ok,im=cap.read()
        if not ok:break
        ims.append(im)
    cap.release()
    for i,keys in [(10,{34:[540,465,690,565],38:[450,490,650,630],40:[350,540,580,690],41:[240,570,550,719]}),
                   (11,{34:[810,465,960,565],38:[850,490,1090,630],40:[900,540,1220,690],41:[930,570,1279,719]})]:
        t=track(root,i,'road_arrow');last=None
        for f in range(34,42):
            x1,y1,x2,y2=[int(v) for v in lerp(keys,f)]
            hsv=cv2.cvtColor(ims[f][y1:y2,x1:x2],cv2.COLOR_BGR2HSV)
            mask=cv2.inRange(hsv,np.array([0,0,140]),np.array([179,85,255]))
            cc,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
            cc=[c for c in cc if cv2.contourArea(c)>80]
            if not cc:continue
            c=max(cc,key=cv2.contourArea);p=cv2.approxPolyDP(c,.008*cv2.arcLength(c,True),True).reshape(-1,2)
            if len(p)<5:continue
            p=p+np.array([x1,y1]);shape(t,f,p,'polygon',attrs={'direction':'straight'});last=(f,p)
        if last:shape(t,last[0]+1,last[1],'polygon',outside=True,attrs={'direction':'straight'})
        else:root.remove(t)
    ET.indent(tree,space='  ');tree.write(OUT/'N99_clip_357_hieu.xml',encoding='utf-8',xml_declaration=True)

if __name__=='__main__':
    refine226();refine357();print('Private drafts updated; frozen overlap and Task-2 files untouched.')
