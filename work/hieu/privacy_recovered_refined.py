"""Local privacy refinement: native-resolution tiles and road-target filtering.

Not a certificate of zero residual PII. Review outputs; never stage media.
"""
from pathlib import Path
import sys,json,hashlib
import cv2,numpy as np
from privacy_ai import plate_boxes,MODELS,ROOT
from privacy_precise import advance,pad
sys.path.insert(0,str(ROOT));from svmlab.cvat_video import load
O=ROOT/'data/recovered_privacy_refined';O.mkdir(exist_ok=True)
def main():
 face=cv2.FaceDetectorYN.create(str(MODELS/'face_detection_yunet_2023mar.onnx'),'',(1280,720),.22,.3,5000);net=cv2.dnn.readNetFromONNX(str(MODELS/'license_plate.onnx'))
 manifest={'status':'AI_refined_visual_QA_required_not_certified_clean','independent_check':False,'method':'whole frame + three overlapping native-resolution lower tiles, YuNet, plate YOLO, two-frame flow; known road-sign/light plate false positives filtered','clips':{}}
 for clip in (sys.argv[1:] or ['011','052','164','224']):
  assert clip in ['011','052','164','224'];who='dung' if clip in ['011','052'] else 'huy';v=load(ROOT/f'submission/cvat_export/v1/N99_clip_{clip}_{who}.xml')
  c=cv2.VideoCapture(str(ROOT/f'data/recovered_sources/clip_{clip}.mp4'));w=cv2.VideoWriter(str(O/f'clip_{clip}.mp4'),cv2.VideoWriter_fourcc(*'mp4v'),5,(1280,720));assert w.isOpened();last=None;previous=[];records=[];tiles=[]
  for f in range(50):
   ok,im=c.read();assert ok;gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);protected=[t.shapes[f].points for t in v.tracks if t.label in ['traffic_sign','traffic_light'] and f in t.shapes];_,faces=face.detect(im);boxes=[]
   if faces is not None:boxes.extend((pad(*a[:4]),'face') for a in faces)
   candidates=plate_boxes(net,im)
   for x in [0,320,640]:
    candidates += [([b[0]+x,b[1]+360,b[2],b[3]],score) for b,score in plate_boxes(net,im[360:720,x:x+640])]
   filtered=0
   for b,score in candidates:
    x,y,bw,bh=b;cx,cy=x+bw/2,y+bh/2
    if any(a<=cx<=z and bb<=cy<=d and bw*bh<=4*(z-a)*(d-bb) for ((a,bb),(z,d)) in protected):filtered+=1;continue
    boxes.append((pad(*b),'plate'))
   propagated=[]
   if last is not None:
    for b,kind,age in previous:
     if age<2:
      moved=advance(b,last,gray)
      if moved is not None:propagated.append((moved,kind,age+1))
   allboxes=[(b,k,0) for b,k in boxes]+propagated;result=im.copy()
   for b,kind,age in allboxes:
    x,y,z,d=np.rint(b).astype(int);x,y=max(0,x),max(0,y);z,d=min(1280,z),min(720,d)
    if z>x and d>y:result[y:d,x:z]=cv2.GaussianBlur(result[y:d,x:z],(0,0),30)
   w.write(result);records.append({'frame':f,'boxes':[[*map(float,b),kind,age] for b,kind,age in allboxes],'road_false_positives_filtered':filtered});tile=cv2.resize(result,(384,216));cv2.putText(tile,f'{clip} f{f}',(5,20),0,.5,(0,0,255),1);tiles.append(tile)
   if f in [0,10,20,30,40,49]:cv2.imwrite(str(O/f'{clip}_native_{f}.jpg'),result)
   last=gray;previous=allboxes
  w.release();c.release()
  for p in range(5):cv2.imwrite(str(O/f'{clip}_screen_{p}.jpg'),np.vstack([np.hstack(tiles[j:j+5]) for j in [p*10,p*10+5]]))
  manifest['clips'][clip]={'frames':50,'masked_regions':sum(len(r['boxes']) for r in records),'road_false_positives_filtered':sum(r['road_false_positives_filtered'] for r in records)};(O/f'{clip}_regions.json').write_text(json.dumps(records,indent=2));(O/'manifest.json').write_text(json.dumps(manifest,indent=2));print(clip,manifest['clips'][clip],flush=True)
if __name__=='__main__':main()
