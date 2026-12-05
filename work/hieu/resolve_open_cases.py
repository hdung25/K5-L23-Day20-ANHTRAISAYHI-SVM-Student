"""Image-supported corrections for the 23 open self-review cases.

External OpenCV/numpy runtime is explicitly authorized. Draft outputs require
visual inspection before CVAT import. No human/Coach approval is manufactured.
"""
from pathlib import Path
import json,copy,xml.etree.ElementTree as E
import cv2,numpy as np
R=Path(__file__).resolve().parents[2];O=R/'data/close_cases';O.mkdir(exist_ok=True)
def frames(clip):
 p=R/f'data/recovered_sources/clip_{clip}.mp4' if clip in ['164','224'] else R/f'data/clips/clip_{clip}.mp4'
 c=cv2.VideoCapture(str(p));ims=[]
 while True:
  ok,im=c.read()
  if not ok:break
  ims.append(im)
 assert len(ims)==50;return ims
def resample(p,n=41):
 p=np.asarray(p,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];u=np.linspace(0,d[-1],n);return np.c_[np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])]
def pts(s):return np.array([[float(v) for v in p.split(',')] for p in s.get('points').split(';')])
def put(s,p):s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in p))
def interpolate(keys,f):
 a=max(k for k in keys if k<=f);b=min(k for k in keys if k>=f);w=(f-a)/(b-a) if a!=b else 0;return np.array(keys[a])*(1-w)+np.array(keys[b])*w
def lane_from_paint(im,cx550,slope,yellow=False,min_y=450):
 hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
 mask=cv2.inRange(hsv,np.array([12,45,100]),np.array([43,255,255])) if yellow else cv2.inRange(hsv,np.array([0,0,130]),np.array([180,100,255]))
 yy,xx=np.mgrid[:720,:1280];dist=abs(xx-(cx550+slope*(yy-550)));mask[(dist>(85 if yellow else 32))|(yy<min_y)|(yy>650 if not yellow else yy>719)]=0
 cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);accepted=[]
 for ct in cs:
  x,y,w,h=cv2.boundingRect(ct);area=cv2.contourArea(ct)
  if area<12 or w<4 or h<3 or w>120 or h>110:continue
  m=cv2.moments(ct)
  if not m['m00']:continue
  cx,cy=m['m10']/m['m00'],m['m01']/m['m00']
  if abs(cx-(cx550+slope*(cy-550)))>(70 if yellow else 28):continue
  accepted.append((cx,cy,area,[x,y,w,h]))
 if not accepted:raise RuntimeError('No visible paint; inspect frame')
 # Component centers, not all bright pixels: avoid a large near patch dominating
 # all the distant dashes. Reject inconsistent component centers before fitting.
 if len(accepted)>=2:
  xy=np.array([[z[1],z[0]] for z in accepted]);best=[]
  for i in range(len(xy)):
   for j in range(i):
    if abs(xy[i,0]-xy[j,0])<15:continue
    a=(xy[i,1]-xy[j,1])/(xy[i,0]-xy[j,0]);b=xy[i,1]-a*xy[i,0]
    if abs(a-slope)>.8:continue
    good=np.abs(xy[:,1]-(a*xy[:,0]+b))<9
    if good.sum()>len(best):best=list(np.flatnonzero(good))
  if len(best)>=2:accepted=[accepted[i] for i in best]
 if len(accepted)>=2:
  a,b=np.polyfit([z[1] for z in accepted],[z[0] for z in accepted],1)
 else:
  a=slope;b=accepted[0][0]-a*accepted[0][1]
 lo=max(min_y,min(z[3][1] for z in accepted));hi=min(650 if not yellow else 719,max(z[3][1]+z[3][3] for z in accepted))
 if hi-lo<15:lo=max(min_y,lo-8);hi=min(719,hi+8)
 ys=np.linspace(hi,lo,9);return np.c_[np.clip(a*ys+b,0,1279),ys],accepted
def main():
 audit={}
 for clip,who in [('164','huy'),('224','huy'),('226','hieu'),('357','hieu')]:
  src=R/f'submission/cvat_export/v1/N99_clip_{clip}_{who}.xml';tree=E.parse(src);root=tree.getroot();ims=frames(clip)
  backup=O/('before_'+src.name)
  if not backup.exists():backup.write_bytes(src.read_bytes())
  ts={int(t.get('id')):t for t in root.findall('track')};detail={}
  # Keep the reviewed foot convention (option A), not arbitrary strongest
  # gradients: those can jump to grass, paving seams or vehicle edges.
  if clip=='164':
   keys={0:[719,436,745,469],1:[729,431,757,469],2:[739,425,765,466],3:[750,416,778,460],5:[781,393,814,444],7:[824,361,866,419],9:[878,326,933,395],10:[912,303,976,389],12:[1040,225,1133,342],13:[1140,158,1258,295]}
   for s in ts[3]:
    f=int(s.get('frame'))
    if f>13:continue
    for k,v in zip(['xtl','ytl','xbr','ybr'],interpolate(keys,f)):s.set(k,f'{v:.2f}')
    # Two-head side-facing pedestrian unit. Color stays unknown until the red
    # lens is actually visible at f13; no invented red/green changes earlier.
    for a in s.findall('attribute'):
     if a.get('name')=='type':a.text='pedestrian'
   guides={40:[250,-1.8],42:[330,-1.9],45:[405,-1.75],49:[470,-1.6]}
   for s in ts[9]:
    f=int(s.get('frame'))
    if s.get('outside')=='1':continue
    cx,sl=interpolate(guides,f);p,found=lane_from_paint(ims[f],cx,sl,True,580)
    if f==42:
     # The automatic yellow mask caught a shoe/wheel highlight. The visible
     # road-paint patch is near (211,621); use its direction, mark occlusion.
     yy=np.linspace(650,600,9);p=np.c_[211-1.9*(yy-621),yy]
    put(s,p);s.set('occluded','1' if f==42 else '0');detail[f]={'yellow_paint_components':found,'manual_visible_patch_override':f==42}
  if clip=='224':
   keys={0:[[0,714],[200,638],[425,548]],5:[[0,682],[160,630],[335,567]],10:[[0,652],[130,613],[250,579]],12:[[0,641],[95,614],[190,586]],15:[[0,630],[15,623],[30,615]]}
   for s in ts[0]:
    f=int(s.get('frame'))
    if s.get('outside')=='1':continue
    a=max(k for k in keys if k<=f);b=min(k for k in keys if k>=f);w=(f-a)/(b-a) if a!=b else 0;put(s,resample(keys[a],9)*(1-w)+resample(keys[b],9)*w)
  if clip=='226':
   # The left curb is no longer traceable accurately behind parked/moving
   # vehicles. Preserve only the observable segment, not a line across cars.
   t=ts[3]
   for s in list(t):
    if int(s.get('frame'))>=10:t.remove(s)
   end=copy.deepcopy(t[-1]);end.set('frame','10');end.set('outside','1');t.append(end)
  if clip=='357':
   guides={0:[620,-2.0],5:[650,-1.25],10:[644,-.9],15:[640,-.55],20:[642,-.5],25:[640,-.45],30:[670,-.15],35:[708,.04],40:[744,.32],45:[790,.8],49:[853,.95]}
   for s in ts[1]:
    f=int(s.get('frame'))
    if s.get('outside')=='1':continue
    cx,sl=interpolate(guides,f);p,found=lane_from_paint(ims[f],cx,sl,False,500 if f>=32 else 450);put(s,p);s.set('occluded','0');detail[f]={'white_paint_components':found}
  E.indent(tree,space='  ');tree.write(O/src.name,encoding='utf-8',xml_declaration=True);audit[clip]=detail;print(clip,'draft corrected',flush=True)
 (O/'paint_components.json').write_text(json.dumps(audit,indent=2))
if __name__=='__main__':main()
