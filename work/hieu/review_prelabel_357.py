"""Reproducible reviewer edits from visual inspection; drafts until verified.

Input is the untouched team-supplied pre-label, not another overlap annotator.
Requires the explicitly permitted separate OpenCV environment.
"""
from pathlib import Path
import copy
import json
import xml.etree.ElementTree as ET
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'data/prelabel_review'
OUT.mkdir(exist_ok=True)


def interp(keys, frame):
    a=max((k for k in keys if k<=frame),default=min(keys))
    b=min((k for k in keys if k>=frame),default=max(keys))
    t=(frame-a)/(b-a) if b!=a else 0
    return np.array(keys[a])*(1-t)+np.array(keys[b])*t


def boundary(image, endpoints):
    # Snap a visually located straight boundary to observed white paint.
    (x1,y1),(x2,y2)=endpoints.reshape(2,2)
    hsv=cv2.cvtColor(image,cv2.COLOR_BGR2HSV)
    points=[]
    for y in np.linspace(y1,y2,14):
        y=int(round(y)); x=x1+(y-y1)*(x2-x1)/(y2-y1)
        lo,hi=max(0,int(x)-22),min(1279,int(x)+22)
        if not 0<=y<720 or hi<=lo: continue
        line=hsv[y,lo:hi+1]
        candidates=np.where((line[:,1]<105)&(line[:,2]>155))[0]+lo
        if len(candidates):
            xx=float(candidates[np.argmin(abs(candidates-x))])
            points.append([xx,y])
    return points if len(points)>=8 else endpoints.reshape(2,2).tolist()


def attributes(shape, values):
    for k,v in values.items(): ET.SubElement(shape,'attribute',name=k).text=v


def main():
    source=ROOT/'submission/prelabel/N99_clip_357_model.xml'
    tree=ET.parse(source); root=tree.getroot()
    tracks={int(t.get('id')):t for t in root.findall('track')}
    untouched={k:ET.tostring(tracks[k]) for k in [10,11]}
    for k in [0,2,4,6,8]: root.remove(tracks[k])
    for k in []:
        t=tracks[k]; t.set('label','lane')
        for s in t:
            pts=np.array([[float(v) for v in p.split(',')] for p in s.get('points').split(';')])
            mean=pts.mean(axis=0); _,_,vh=np.linalg.svd(pts-mean,full_matrices=False)
            v=vh[0]; d=(pts-mean)@v
            a,b=mean+v*d.min(),mean+v*d.max()
            s.tag='polyline'; s.set('points',';'.join(f'{p[0]:.2f},{p[1]:.2f}' for p in [a,b]))
            for child in list(s): s.remove(child)
            attributes(s,{'position':'R1','style':'dashed','color':'white','kind':'single'})
    guides={
        1:{0:[0,585,600,452],3:[0,575,640,435],8:[0,615,660,440],17:[0,620,480,455],25:[0,655,500,465],35:[0,678,500,480],45:[180,719,600,480],49:[243,719,610,480]},
        5:{0:[1050,495,990,450],3:[1240,620,1000,460],8:[1280,625,980,440],17:[1280,616,1000,480],25:[1280,605,980,470],35:[1280,588,985,480],45:[1280,570,910,455],49:[1280,564,910,453]},
        3:{0:[550,600,820,430],3:[580,580,830,420],8:[430,700,790,410],17:[520,650,750,420],25:[590,710,730,415],35:[700,690,730,410],45:[900,700,760,425],49:[960,700,780,430]},
    }
    cap=cv2.VideoCapture(str(ROOT/'data/clips/clip_357.mp4'))
    tracks[3].set('label','lane')
    for k in [1,3,5]:
        for child in list(tracks[k]): tracks[k].remove(child)
    for f in range(50):
        ok,im=cap.read(); assert ok
        for k in [1,3,5]:
            pts=boundary(im,interp(guides[k],f))
            s=ET.SubElement(tracks[k],'polyline',frame=str(f),outside='0',occluded='0',keyframe='1',z_order='0',points=';'.join(f'{x:.2f},{y:.2f}' for x,y in pts))
            attributes(s,{'position':{1:'L1',3:'R1',5:'R2'}[k],'style':'dashed' if k==3 else 'solid','color':'white','kind':'single'})
    cap.release()
    # Fill detector sampling holes on the same sign; preserve observed boxes.
    t=tracks[7]; by_frame={int(s.get('frame')):s for s in t}
    for f in range(min(by_frame),max(by_frame)+1):
        if f in by_frame: continue
        a=max(k for k in by_frame if k<f); b=min(k for k in by_frame if k>f)
        s=copy.deepcopy(by_frame[a]); s.set('frame',str(f)); s.set('outside','0')
        for key in ['xtl','ytl','xbr','ybr']:
            v=float(by_frame[a].get(key))+(float(by_frame[b].get(key))-float(by_frame[a].get(key)))*(f-a)/(b-a)
            s.set(key,f'{v:.2f}')
        t.append(s)
    t[:]=sorted(t,key=lambda s:int(s.get('frame')))
    # The upper 10-tonne restriction sign is distinct from unreviewed #11.
    t=ET.SubElement(root,'track',id='12',label='traffic_sign',source='manual')
    boxes={0:[982,136,1030,178],1:[982,120,1030,163],2:[979,96,1030,139],3:[975,68,1032,115],4:[974,32,1033,82],5:[973,0,1034,36]}
    for f,b in boxes.items():
        s=ET.SubElement(t,'box',frame=str(f),outside='0',occluded='0',keyframe='1',z_order='0',**dict(zip(['xtl','ytl','xbr','ybr'],map(str,b))))
        attributes(s,{'group':'prohibitory'})
    s=copy.deepcopy(t[-1]); s.set('frame','6');s.set('outside','1');t.append(s)
    for k in [10,11]: assert ET.tostring(tracks[k])==untouched[k], f'Unreviewed track {k} changed'
    ET.indent(tree,space='  ')
    tree.write(OUT/'N99_clip_357_review.xml',encoding='utf-8',xml_declaration=True)
    print('Draft: 8 tracks; input IDs 10 and 11 preserved unchanged. Visual QA required.')


if __name__=='__main__': main()
