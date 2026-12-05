"""AI-assisted private-clip drafts made for Huy, explicitly not human-independent.

Uses separately authorized OpenCV/numpy runtime. Pixel review required before
import. Keeps original supplied prelabels unchanged. Never stages media.
"""
from pathlib import Path
import json,xml.etree.ElementTree as E
import cv2,numpy as np
R=Path(__file__).resolve().parents[2];O=R/'data/group_completion';O.mkdir(exist_ok=True)
def frames(clip):
 c=cv2.VideoCapture(str(R/f'data/recovered_sources/clip_{clip}.mp4'));out=[]
 while True:
  ok,im=c.read()
  if not ok:break
  out.append(im)
 assert len(out)==50;return out
def base(clip):
 tree=E.parse(R/f'work/huy/prelabel_clip_{clip}_model.xml');root=tree.getroot()
 for t in root.findall('track'):root.remove(t)
 root.find('meta/task/name').text=f'N99_clip_{clip}_huy_AI_assisted'
 return tree,root
def track(root,i,label):return E.SubElement(root,'track',id=str(i),label=label,source='manual')
def shape(t,f,p,outside=False,occluded=False,**attrs):
 a=dict(frame=str(f),keyframe='1',outside=str(int(outside)),occluded=str(int(occluded)),z_order='0')
 if t.get('label') in ['traffic_sign','traffic_light']:a.update({k:f'{v:.2f}' for k,v in zip(['xtl','ytl','xbr','ybr'],p)});tag='box'
 else:a['points']=';'.join(f'{x:.2f},{y:.2f}' for x,y in p);tag='polyline'
 s=E.SubElement(t,tag,**a)
 for k,v in attrs.items():E.SubElement(s,'attribute',name=k).text=v
 return s
def end(t,f):
 import copy
 s=copy.deepcopy(t[-1]);s.set('frame',str(f));s.set('outside','1');t.append(s)
def resample(p,n=9):
 p=np.array(p,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];u=np.linspace(0,d[-1],n)
 return np.c_[np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])]
def interp(keys,f,poly=False):
 a=max(k for k in keys if k<=f);b=min(k for k in keys if k>=f);w=(f-a)/(b-a) if a!=b else 0
 x=resample(keys[a]) if poly else np.array(keys[a]);y=resample(keys[b]) if poly else np.array(keys[b]);return x*(1-w)+y*w
def line(root,i,label,keys,start,last,occluded=(),**attrs):
 t=track(root,i,label)
 for f in range(start,last+1):shape(t,f,interp(keys,f,True),occluded=f in occluded,**attrs)
 if last<49:end(t,last+1)
 return t
def gray_sign(im):
 return cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
def follow_box(ims,first):
 box=np.array(first,float);out={0:box.copy()}
 for f in range(1,12):
  mask=np.zeros((720,1280),np.uint8);x,y,z,w=np.clip(np.rint(box),[0,0,0,0],[1279,719,1279,719]).astype(int);mask[max(0,y-3):min(720,w+4),max(0,x-3):min(1280,z+4)]=255
  p=cv2.goodFeaturesToTrack(gray_sign(ims[f-1]),70,.01,3,mask=mask)
  if p is None or len(p)<4:break
  q,st,_=cv2.calcOpticalFlowPyrLK(gray_sign(ims[f-1]),gray_sign(ims[f]),p,None,winSize=(25,25),maxLevel=4)
  good=st.ravel()==1;p,q=p.reshape(-1,2)[good],q.reshape(-1,2)[good]
  if len(p)<4:break
  m,_=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=3)
  if m is None:break
  corners=np.array([[box[0],box[1],1],[box[2],box[3],1]])@m.T;box=np.r_[corners[0],corners[1]]
  if box[3]<0 or box[2]<0:break
  b=np.clip(box,[0,0,0,0],[1279,719,1279,719])
  if min(b[2:]-b[:2])<10:break
  out[f]=b
 return out
def build164():
 ims=frames('164');tree,root=base('164');cand=json.loads((O/'164_color_candidates.json').read_text());primary=track(root,0,'traffic_light');vertical=track(root,1,'traffic_light');info=track(root,2,'traffic_sign')
 xs=[752,763,775,790,805,823,845,871,904,948,1004,1083,1194];ys=[483,480,478,474,470,466,460,453,445,434,420,400,373]
 for f in range(10):
  choices=[b for b in cand[str(f)]['green'] if 600<b[0]<850 and b[1]<300 and b[4]>60];b=max(choices,key=lambda b:b[4]);x,y,z,w,_=b;ww=z-x
  shape(primary,f,[max(0,x-2.5*ww),max(0,y-5),z+5,w+5],color='green',type='vehicle')
 end(primary,10)
 for f in range(13):
  choices=[b for b in cand[str(f)]['green'] if abs((b[0]+b[2])/2-xs[f])<18 and abs((b[1]+b[3])/2-ys[f])<18];b=max(choices,key=lambda b:b[4]);x,y,z,w,_=b;ww=z-x;cx=(x+z)/2
  shape(vertical,f,[x-4,y-3.8*ww,z+4,w+4],color='green',type='vehicle')
  guide=[cx-3.8*ww,y-10*ww,cx+1.2*ww,y-7*ww];a,bb,c,d=np.clip(np.rint(guide),[0,0,0,0],[1279,719,1279,719]).astype(int)
  hsv=cv2.cvtColor(ims[f],cv2.COLOR_BGR2HSV);mask=cv2.inRange(hsv,np.array([90,85,40]),np.array([145,255,255]));crop=mask[max(0,bb-15):min(720,d+15),max(0,a-15):min(1280,c+15)];cs,_=cv2.findContours(crop,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
  cs=[ct for ct in cs if cv2.contourArea(ct)>30]
  if cs:
   xx,yy,ww,hh=cv2.boundingRect(max(cs,key=cv2.contourArea));guide=[max(0,a-15)+xx-2,max(0,bb-15)+yy-2,max(0,a-15)+xx+ww+2,max(0,bb-15)+yy+hh+2]
  shape(info,f,guide,group='information')
 end(vertical,13)
 # Replace the heuristic sign boxes with image-reviewed corner guides.
 for s in list(info):info.remove(s)
 infokeys={0:[730,410,766,435],5:[790,371,841,401],10:[944,267,1017,316],12:[1105,176,1206,253],13:[1210,90,1279,167]}
 for f in range(14):shape(info,f,interp(infokeys,f),group='information')
 end(info,14)
 side=track(root,9,'traffic_light')
 sidekeys={0:[711,436,738,470],5:[765,400,804,449],10:[912,305,976,389],12:[1040,235,1150,345],13:[1140,158,1258,295]}
 for f in range(14):shape(side,f,interp(sidekeys,f),color='red' if f==13 else 'unknown',type='vehicle')
 end(side,14)
 # The later no-parking sign is a real red/blue disc, not storefront text.
 sign=track(root,3,'traffic_sign');boxes={};cxkeys={31:0,34:60,35:171,36:270,37:370,38:455,39:540,40:615,41:690,42:765,43:830,44:915,45:1055,46:1230}
 cykeys={31:400,34:394,35:399,36:400,37:398,38:383,39:375,40:355,41:330,42:312,43:290,44:250,45:160,46:100}
 for f in range(34,47):
  cx=float(interp(cxkeys,f));hsv=cv2.cvtColor(ims[f],cv2.COLOR_BGR2HSV);mask=cv2.inRange(hsv,np.array([0,110,50]),np.array([12,255,255]))|cv2.inRange(hsv,np.array([165,110,50]),np.array([180,255,255]));mask[500:]=0
  mask[:,:max(0,int(cx)-180)]=0;mask[:,min(1280,int(cx)+180):]=0;cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);valid=[]
  for ct in cs:
   x,y,w,h=cv2.boundingRect(ct);area=cv2.contourArea(ct)
   cy=float(interp(cykeys,f))
   if 20<w<200 and 20<h<200 and .65<w/h<1.5 and area>w*h*.12 and abs(y+h/2-cy)<65:valid.append((abs(x+w/2-cx)+2*abs(y+h/2-cy)-area*.005,[x,y,x+w,y+h]))
  if not valid:continue
  b=min(valid,key=lambda x:x[0])[1];boxes[f]=b;shape(sign,f,b,group='prohibitory')
 if len(sign):end(sign,max(boxes)+1)
 else:root.remove(sign)
 graybacks={4:{0:[363,216,429,278],1:[349,189,417,255],2:[325,156,402,230],3:[297,117,383,197],4:[268,62,365,152],5:[231,0,340,98],6:[188,0,295,29]},5:{0:[360,278,430,340],1:[346,259,420,326],2:[320,235,403,311],3:[291,202,385,285],4:[260,157,363,251],5:[222,100,335,204],6:[175,36,301,159],7:[85,0,244,65]}}
 for i,bb in graybacks.items():
  t=track(root,i,'traffic_sign')
  for f,p in bb.items():shape(t,f,p,group='other')
  end(t,max(bb)+1)
 line(root,6,'road_curb',{0:[[940,719],[820,663],[735,624],[690,608]],5:[[947,719],[850,675],[760,633],[711,614],[730,607]],10:[[955,719],[830,670],[771,638],[770,622],[803,606]],13:[[944,719],[856,678],[831,653],[835,632],[861,619],[900,607]],15:[[1000,719],[941,687],[925,657],[938,633],[972,616],[1010,608]],17:[[1080,719],[1020,688],[1000,658],[1020,638],[1070,622],[1100,617]],19:[[1185,719],[1160,687],[1168,664],[1200,647],[1240,640]],20:[[1275,719],[1262,700],[1256,680],[1265,660]]},0,20)
 line(root,7,'road_curb',{29:[[0,669],[180,655],[360,636],[480,620]],32:[[0,677],[350,676],[590,662],[750,641]],35:[[0,611],[120,659],[280,680],[500,700],[800,719]],37:[[150,587],[250,625],[350,665],[450,690],[550,719]],39:[[315,587],[420,628],[510,670],[550,695],[600,719]],41:[[470,587],[560,637],[650,685],[710,719]],45:[[610,600],[700,650],[800,697],[850,719]],49:[[720,623],[800,660],[900,700],[950,719]]},29,49,occluded=range(42,50))
 line(root,8,'lane',{40:[[0,706],[120,650],[240,600]],45:[[150,719],[300,650],[450,590]],49:[[235,719],[350,650],[460,590]]},40,49,occluded=range(43,50),position='other',style='dashed',color='yellow',kind='single')
 return tree
def build224():
 tree,root=base('224')
 line(root,0,'road_curb',{0:[[0,714],[200,638],[425,548]],5:[[0,700],[180,635],[380,548]],10:[[0,677],[120,630],[260,574]],15:[[0,640],[45,624],[95,610]]},0,15)
 line(root,1,'road_curb',{0:[[1279,714],[1080,648],[900,594],[745,550]],10:[[1210,719],[1000,650],[830,594],[680,548]],20:[[1010,719],[890,661],[760,602],[630,545]],30:[[1070,719],[920,657],[770,597],[640,544]],40:[[1020,719],[880,658],[755,602],[650,550]],49:[[1030,719],[875,654],[740,597],[620,540]]},0,49,occluded=range(18,29))
 return tree
def main():
 for clip,builder in [('164',build164),('224',build224)]:
  tree=builder();E.indent(tree,space='  ');tree.write(O/f'N99_clip_{clip}_huy.xml',encoding='utf-8',xml_declaration=True);print(clip,len(tree.getroot().findall('track')),'tracks, review before import')
if __name__=='__main__':main()
