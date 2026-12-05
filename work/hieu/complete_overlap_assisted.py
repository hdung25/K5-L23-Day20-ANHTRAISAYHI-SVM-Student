"""Additional AI-assisted overlap review, explicitly NOT independent IAA.

Does not alter either original v0. Uses fresh image guides for the second v1;
never presents this as Dung's independent work. Provisional reference shares
this review and cannot support unbiased grading. Human validation remains due.
"""
from pathlib import Path
import xml.etree.ElementTree as E,json,copy
import cv2,numpy as np
from complete_group_private import line,track,shape,end
R=Path(__file__).resolve().parents[2];O=R/'data/group_completion'
def main():
 tree=E.parse(R/'submission/cvat_export/v0/N99_clip_086_dung.xml');root=tree.getroot()
 for t in root.findall('track'):root.remove(t)
 root.find('meta/task/name').text='N99_clip_086_dung_AI_ASSISTED_NOT_INDEPENDENT'
 yellow={0:[[170,719],[285,650],[370,600],[450,555]],5:[[190,719],[320,650],[422,600],[510,555]],10:[[170,719],[310,650],[410,600],[500,555]],15:[[150,719],[285,650],[385,600],[465,555]],20:[[190,719],[320,650],[410,600],[490,555]],25:[[150,719],[280,650],[385,600],[470,555]],30:[[170,719],[310,650],[415,600],[500,555]],35:[[260,719],[370,650],[450,600],[520,555]],40:[[200,719],[330,650],[430,600],[510,555]],49:[[270,719],[370,650],[455,600],[525,555]]}
 white={0:[[910,719],[820,650],[770,600],[720,555]],5:[[900,719],[825,650],[775,600],[730,555]],10:[[870,719],[820,650],[775,600],[730,555]],15:[[860,719],[810,650],[770,600],[730,555]],20:[[900,719],[840,650],[795,600],[750,555]],25:[[900,719],[840,650],[800,600],[760,555]],30:[[900,719],[830,650],[775,600],[730,555]],35:[[930,719],[850,650],[800,600],[745,555]],40:[[940,719],[860,650],[805,600],[750,555]],49:[[950,719],[870,650],[815,600],[755,555]]}
 line(root,0,'lane',yellow,0,49,occluded=range(0,9),position='L1',style='solid',color='yellow',kind='single')
 line(root,1,'lane',white,0,49,occluded=[10,11,12,17,18,19,20,21,22,23,24,25,26,34,35,36,37,38,39,40],position='R1',style='dashed',color='white',kind='single')
 # Blue/red prohibitory disc. Storefront/community notice boards are excluded.
 sign=track(root,2,'traffic_sign');cap=cv2.VideoCapture(str(R/'data/clips/clip_086.mp4'));records={}
 xs={0:765,10:784,18:815,26:850,35:888,40:939,45:1035,49:1157};ys={0:455,10:452,18:447,26:439,35:428,40:416,45:402,49:386}
 def scalar(keys,f):
  a=max(k for k in keys if k<=f);b=min(k for k in keys if k>=f);return keys[a] if a==b else keys[a]+(keys[b]-keys[a])*(f-a)/(b-a)
 for f in range(50):
  ok,im=cap.read();assert ok
  if 19<=f<=25:continue
  cx,cy=scalar(xs,f),scalar(ys,f);hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);mask=cv2.inRange(hsv,np.array([90,70,25]),np.array([145,255,255]));mask[:max(0,int(cy)-35)]=0;mask[min(720,int(cy)+36):]=0;mask[:,:max(0,int(cx)-50)]=0;mask[:,min(1280,int(cx)+51):]=0
  mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8));cs,_=cv2.findContours(mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE);valid=[]
  for ct in cs:
   x,y,w,h=cv2.boundingRect(ct)
   if 7<=w<=65 and 7<=h<=65 and .6<w/h<1.6 and cv2.contourArea(ct)>25:valid.append((abs(x+w/2-cx)+abs(y+h/2-cy),[max(0,x-2),max(0,y-2),min(1279,x+w+2),min(719,y+h+2)]))
  if not valid:raise RuntimeError(f'Review sign f{f}: no candidate')
  box=min(valid,key=lambda x:x[0])[1];records[f]=box;shape(sign,f,box,occluded=f in [18,26],group='prohibitory')
 # Explicit outside at first full occlusion, same ID resumes at f26.
 outside=copy.deepcopy(sign[18]);outside.set('frame','19');outside.set('outside','1');sign.insert(19,outside)
 E.indent(tree,space='  ');tree.write(O/'N99_clip_086_dung.xml',encoding='utf-8',xml_declaration=True)
 (O/'086_assisted_sign_boxes.json').write_text(json.dumps(records,indent=2));print('3 tracks / 50 frames; review before import; not independent')
if __name__=='__main__':main()
