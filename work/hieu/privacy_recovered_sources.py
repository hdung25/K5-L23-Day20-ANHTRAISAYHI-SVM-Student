"""First privacy pass for recovered clips; visual QA remains required."""
from pathlib import Path
import json,sys
import cv2,numpy as np
from privacy_ai import plate_boxes,MODELS,ROOT
from privacy_precise import advance,pad
O=ROOT/'data/recovered_privacy';O.mkdir(exist_ok=True)
def main():
 face=cv2.FaceDetectorYN.create(str(MODELS/'face_detection_yunet_2023mar.onnx'),'',(1280,720),.25,.3,5000)
 plates=cv2.dnn.readNetFromONNX(str(MODELS/'license_plate.onnx'));manifest=json.loads((O/'manifest.json').read_text()) if (O/'manifest.json').exists() else {'status':'first_pass_only_visual_QA_pending','independent_privacy_check':False,'clips':{}}
 clips=sys.argv[1:] or ['011','052','164','224']
 assert set(clips)<=set(['011','052','164','224'])
 for clip in clips:
  cap=cv2.VideoCapture(str(ROOT/f'data/recovered_sources/clip_{clip}.mp4'));writer=cv2.VideoWriter(str(O/f'clip_{clip}.mp4'),cv2.VideoWriter_fourcc(*'mp4v'),5,(1280,720));assert writer.isOpened();last=None;previous=[];records=[];tiles=[];f=0
  while True:
   ok,im=cap.read()
   if not ok:break
   gray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);_,faces=face.detect(im);boxes=[]
   if faces is not None:boxes.extend(pad(*r[:4]) for r in faces)
   boxes.extend(pad(*box) for box,score in plate_boxes(plates,im))
   propagated=[]
   if last is not None:
    for box,age in previous:
     if age<2:
      moved=advance(box,last,gray)
      if moved is not None:propagated.append((moved,age+1))
   allboxes=[(b,0) for b in boxes]+propagated;result=im.copy()
   for b,age in allboxes:
    x,y,z,w=b;x,y=max(0,int(x)),max(0,int(y));z,w=min(1280,int(z)),min(720,int(w))
    if z>x and w>y:result[y:w,x:z]=cv2.GaussianBlur(result[y:w,x:z],(0,0),30)
   records.append(len(allboxes));writer.write(result);tile=cv2.resize(result,(384,216));cv2.putText(tile,f'{clip} f{f}',(5,20),0,.5,(0,0,255),1);tiles.append(tile)
   last=gray;previous=allboxes;f+=1
  writer.release();cap.release();assert f==50
  for page in range(5):cv2.imwrite(str(O/f'{clip}_screen_{page}.jpg'),np.vstack([np.hstack(tiles[j:j+5]) for j in [page*10,page*10+5]]))
  manifest['clips'][clip]={'frames':f,'masked_candidate_boxes':sum(records),'per_frame':records};(O/'manifest.json').write_text(json.dumps(manifest,indent=2));print(clip,50,'first-pass frames, visual review pending',flush=True)
if __name__=='__main__':main()
