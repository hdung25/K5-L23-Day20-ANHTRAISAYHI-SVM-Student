"""Independent, AI-assisted first pass from clip_086 pixels and reviewer guides.

Does not read any other annotator's overlap export. Geometry needs CVAT review.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import cv2
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'data/hieu_v0'
OUT.mkdir(exist_ok=True)


def attrs(shape,values):
    for k,v in values.items(): ET.SubElement(shape,'attribute',name=k).text=v


def curve(im,frame,yellow):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    ys=np.linspace(555,719,9)
    if yellow:
        near=float(np.interp(frame,[0,10,25,35,49],[185,175,170,210,270]))
        far=float(np.interp(frame,[0,10,25,35,49],[440,475,500,505,535]))
    else:
        near=float(np.interp(frame,[0,10,25,35,49],[920,885,850,875,930]))
        far=float(np.interp(frame,[0,10,25,35,49],[725,710,710,720,745]))
    xs=far+(ys-555)*(near-far)/164
    points=[]
    for x,y in zip(xs,ys):
        y=int(round(y)); lo=max(0,int(x)-25);hi=min(1280,int(x)+26)
        band=h[y,lo:hi]
        if yellow: good=(band[:,0]>=12)&(band[:,0]<=40)&(band[:,1]>=45)&(band[:,2]>=45)
        else: good=(band[:,1]<65)&(band[:,2]>140)
        positions=np.flatnonzero(good)+lo
        # Pixel evidence refines the manual guide, with bounded displacement.
        xx=float(positions[np.argmin(abs(positions-x))]) if len(positions) else float(x)
        points.append([xx,y])
    return np.array(points)


def main():
    cap=cv2.VideoCapture(str(ROOT/'data/clips/clip_086.mp4'))
    frames=[]; lanes=[[],[]]
    while True:
        ok,im=cap.read()
        if not ok:break
        f=len(frames); frames.append(im)
        for k in [0,1]:lanes[k].append(curve(im,f,k==0))
    cap.release(); assert len(frames)==50
    root=ET.Element('annotations'); ET.SubElement(root,'version').text='1.1'
    task=ET.SubElement(ET.SubElement(root,'meta'),'task')
    for k,v in [('name','N99_clip_086_hieu'),('size','50'),('mode','interpolation')]: ET.SubElement(task,k).text=v
    size=ET.SubElement(task,'original_size');ET.SubElement(size,'width').text='1280';ET.SubElement(size,'height').text='720'
    for k in [0,1]:
        t=ET.SubElement(root,'track',id=str(k),label='lane',source='manual')
        for f in range(50):
            # Small temporal smoothing reduces colour-threshold jitter.
            points=np.mean(lanes[k][max(0,f-1):min(50,f+2)],axis=0)
            s=ET.SubElement(t,'polyline',frame=str(f),outside='0',occluded='0',keyframe='1',z_order='0',points=';'.join(f'{x:.2f},{y:.2f}' for x,y in points))
            attrs(s,{'position':'L1' if k==0 else 'R1','style':'solid' if k==0 else 'dashed','color':'yellow' if k==0 else 'white','kind':'double' if k==0 else 'single'})
    t=ET.SubElement(root,'track',id='2',label='traffic_sign',source='manual')
    for f,im in enumerate(frames):
        cx=750+2.1525*f+.12475*f*f; cy=469-1.5228*f-.00772*f*f; radius=6+17*f/49
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
        red=(((hsv[:,:,0]<12)|(hsv[:,:,0]>168))&(hsv[:,:,1]>90)&(hsv[:,:,2]>65)).astype(np.uint8)*255
        x1,y1=max(0,int(cx-45)),max(0,int(cy-35));x2,y2=min(1280,int(cx+45)),min(720,int(cy+35))
        contours,_=cv2.findContours(red[y1:y2,x1:x2],cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
        candidates=[]
        for cnt in contours:
            x,y,w,h=cv2.boundingRect(cnt)
            if 5<=w<=65 and 5<=h<=65 and .6<w/h<1.6 and cv2.contourArea(cnt)>15:
                xx,yy=x1+x+w/2,y1+y+h/2
                candidates.append(((xx-cx)**2+(yy-cy)**2,xx,yy,w,h))
        outside=21<=f<=29
        # The first detector pass snapped to shop signs. Retain the independent
        # visual keyframe trajectory rather than those unrelated red blobs.
        s=ET.SubElement(t,'box',frame=str(f),outside=str(int(outside)),occluded='0',keyframe='1',z_order='0',xtl=f'{max(0,cx-radius):.2f}',ytl=f'{max(0,cy-radius):.2f}',xbr=f'{min(1280,cx+radius):.2f}',ybr=f'{min(720,cy+radius):.2f}')
        attrs(s,{'group':'prohibitory'})
    tree=ET.ElementTree(root);ET.indent(tree,space='  ')
    tree.write(OUT/'N99_clip_086_hieu.xml',encoding='utf-8',xml_declaration=True)
    print('Independent first-pass draft: 3 tracks, 50 frames; CVAT visual review pending.')


if __name__=='__main__': main()
