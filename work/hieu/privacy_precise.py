"""Refined privacy pass: detections + short optical-flow propagation.

Run in the separate, user-approved day20-ai environment. No media is committed.
Broad body/traffic masks from the initial draft are deliberately not used.
"""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
import cv2
import numpy as np
from privacy_ai import plate_boxes, MODELS, ROOT
from prepare_privacy import box_at

OUT=ROOT/'data/privacy_refined'


def advance(box,old,new):
    x1,y1,x2,y2=box
    pts=np.array([[x,y] for x in np.linspace(x1+2,x2-2,4) for y in np.linspace(y1+2,y2-2,4)],dtype=np.float32).reshape(-1,1,2)
    nxt,status,_=cv2.calcOpticalFlowPyrLK(old,new,pts,None,winSize=(21,21),maxLevel=3)
    if nxt is None:return None
    good=status.reshape(-1)==1
    if good.sum()<6:return None
    a,b=pts.reshape(-1,2)[good],nxt.reshape(-1,2)[good]
    shift=np.median(b-a,axis=0)
    if np.linalg.norm(shift)>140:return None
    return [float(x1+shift[0]),float(y1+shift[1]),float(x2+shift[0]),float(y2+shift[1])]


def pad(x,y,w,h):
    px,py=max(5,w*.2),max(5,h*.25)
    return [max(0,int(x-px)),max(0,int(y-py)),min(1280,int(x+w+px+1)),min(720,int(y+h+py+1))]


def main():
    OUT.mkdir(exist_ok=True)
    face=cv2.FaceDetectorYN.create(str(MODELS/'face_detection_yunet_2023mar.onnx'),'',(1280,720),.30,.3,5000)
    plates=cv2.dnn.readNetFromONNX(str(MODELS/'license_plate.onnx'))
    manifest={'status':'processed_with_visual_QA_pending','method':'YuNet + plate detector; 2-frame bidirectional optical flow; compact manual backup patches','clips':{}}
    if (OUT/'manifest.json').exists():
        manifest['clips']=json.loads((OUT/'manifest.json').read_text(encoding='utf-8')).get('clips',{})
    manual={
        'clip_086':[
            {'span':[0,49],'keys':{0:[610,480,675,518],49:[610,465,680,505]}},
            {'span':[0,49],'keys':{0:[315,665,370,719],10:[520,620,570,680],25:[775,570,825,625],49:[875,550,930,610]}},
            {'span':[5,35],'keys':{5:[1230,620,1279,700],10:[1120,575,1235,635],15:[1050,560,1120,625],25:[835,505,885,555],35:[790,485,835,525]}},
            {'span':[29,49],'keys':{29:[1220,645,1279,700],35:[1040,590,1095,640],40:[880,540,930,590],49:[705,505,750,550]}},
            {'span':[32,49],'keys':{32:[1230,620,1279,700],40:[1150,580,1210,650],49:[1130,565,1200,630]}},
        ],
        'clip_226':[
            {'span':[0,12],'keys':{0:[0,350,500,490],12:[0,350,160,490]}},
            {'span':[25,30],'keys':{25:[620,410,690,480],27:[535,400,610,480],28:[430,375,530,475],29:[250,325,380,460],30:[0,270,140,455]}},
        ],
        'clip_357':[
            {'span':[0,49],'keys':{0:[260,525,305,568],5:[485,475,535,522],10:[585,460,635,510],20:[620,450,670,502],30:[625,450,675,502],40:[655,455,705,510],49:[730,460,785,515]}},
        ],
    }
    # Round-2 visual screening: compact corrections for missed moving plates
    # and the crossing pedestrian's head. Never interpret these as CVAT classes.
    manual['clip_086'] += [
        {'span':[29,49],'keys':{29:[1215,650,1279,715],30:[1190,630,1260,695],33:[1035,580,1105,640],35:[950,565,1020,625],40:[775,520,845,585],45:[695,505,765,570],49:[690,500,765,570]}},
        {'span':[31,49],'keys':{31:[1240,610,1279,665],33:[1170,555,1235,615],35:[1145,555,1215,615],40:[1135,560,1210,625],45:[1100,560,1180,630],49:[1090,555,1170,625]}},
    ]
    manual['clip_226'] += [
        {'span':[38,48],'keys':{38:[730,365,785,425],40:[690,375,745,435],42:[595,385,650,445],44:[450,365,510,425],46:[260,350,320,410],48:[0,330,65,395]}},
    ]
    manual['clip_357'] += [
        {'span':[10,46],'keys':{10:[780,415,825,455],20:[755,405,805,450],30:[785,425,840,470],35:[845,430,900,480],40:[975,440,1040,500],43:[1080,455,1155,525],45:[1210,480,1279,550],46:[1250,480,1279,550]}},
        {'span':[30,49],'keys':{30:[735,420,785,460],35:[750,425,805,470],40:[760,425,810,475],45:[800,430,850,480],49:[855,440,915,490]}},
        {'span':[27,49],'keys':{27:[425,425,480,475],30:[500,425,555,470],35:[570,420,620,465],40:[605,420,655,465],49:[655,430,705,475]}},
    ]
    for clip in (sys.argv[1:] or ['clip_086','clip_226','clip_357']):
        protect_file={
            'clip_086':ROOT/'submission/cvat_export/v0/N99_clip_086_hieu.xml',
            'clip_226':ROOT/'data/private_refined/N99_clip_226_hieu.xml',
            'clip_357':ROOT/'data/private_refined/N99_clip_357_hieu.xml',
        }[clip]
        protected={f:[] for f in range(50)}
        for track in ET.parse(protect_file).getroot().findall('track'):
            if track.get('label') not in ['traffic_sign','traffic_light']:continue
            for shape in track.findall('box'):
                if shape.get('outside')=='1':continue
                protected[int(shape.get('frame'))].append([float(shape.get(k)) for k in ['xtl','ytl','xbr','ybr']])
        cap=cv2.VideoCapture(str(ROOT/'data/clips'/f'{clip}.mp4'));frames=[]
        while True:
            ok,im=cap.read()
            if not ok:break
            frames.append(im)
        cap.release();assert len(frames)==50
        gray=[cv2.cvtColor(im,cv2.COLOR_BGR2GRAY) for im in frames]
        base=[]
        for f,im in enumerate(frames):
            _,faces=face.detect(im); found=[]
            if faces is not None:
                for row in faces:
                    if row[1]+row[3]/2>=350:found.append({'type':'face','box':pad(*row[:4]),'confidence':float(row[-1])})
            found.extend({'type':'plate','box':pad(*b),'confidence':score} for b,score in plate_boxes(plates,im) if b[1]+b[3]/2>=390)
            base.append(found)
        regions=[list(x) for x in base]
        for f,found in enumerate(base):
            for det in found:
                for direction in [-1,1]:
                    box=det['box'];previous=f
                    for step in [1,2]:
                        k=f+direction*step
                        if not 0<=k<50:break
                        box=advance(box,gray[previous],gray[k])
                        if box is None:break
                        regions[k].append({'type':det['type']+'_propagated','box':box,'confidence':det['confidence']})
                        previous=k
        writer=cv2.VideoWriter(str(OUT/f'{clip}.mp4'),cv2.VideoWriter_fourcc(*'mp4v'),5,(1280,720));assert writer.isOpened()
        fd=OUT/(clip+'_frames');fd.mkdir(exist_ok=True)
        for f,(im,rr) in enumerate(zip(frames,regions)):
            for r in manual[clip]:
                if r['span'][0]<=f<=r['span'][1]:rr.append({'type':'manual_backup','box':box_at(r,f),'confidence':1.0})
            result=im.copy()
            for r in rr:
                x1,y1,x2,y2=[round(v) for v in r['box']]
                x1,x2=max(0,x1),min(1280,x2);y1,y2=max(0,y1),min(720,y2)
                cx,cy=(x1+x2)/2,(y1+y2)/2
                # Manually verified sign faces are not human faces/plates.
                # This suppresses detector false positives on sign lettering.
                if any(a<=cx<=c and b<=cy<=d for a,b,c,d in protected[f]):continue
                if x2>x1 and y2>y1:result[y1:y2,x1:x2]=cv2.GaussianBlur(im[y1:y2,x1:x2],(0,0),30)
            # A propagated false positive can overlap a sign although its center
            # lies outside it. Restore only the reviewed, visible sign rectangle.
            for a,b,c,d in protected[f]:
                x1,y1,x2,y2=max(0,int(a)),max(0,int(b)),min(1280,int(c)+1),min(720,int(d)+1)
                result[y1:y2,x1:x2]=im[y1:y2,x1:x2]
            writer.write(result);cv2.imwrite(str(fd/f'{f:03d}.jpg'),result)
        writer.release()
        manifest['clips'][clip]={'frame_count':50,'regions':regions,'source_sha256':hashlib.sha256((ROOT/'data/clips'/f'{clip}.mp4').read_bytes()).hexdigest()}
        (OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
        print(f'{clip}: processed 50 frames, {sum(len(r) for r in regions)} detector/propagation/backup boxes',flush=True)


if __name__=='__main__':main()
