"""First-pass private clip draft under guideline v0, pending cross review/v1.

Geometry comes from visible boundary keyframes, never another person's labels.
"""
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import cv2

ROOT=Path(__file__).resolve().parents[2]
GUIDES={
    'lane_left':{0:[0,705,300,600,560,520],10:[0,685,330,575,555,520],20:[0,680,300,600,530,550],24:[0,680,300,600,530,550]},
    'lane_right':{0:[920,719,840,610,810,525],10:[1120,719,990,610,890,545],20:[1090,719,990,640,975,600],30:[1250,719,1130,650,1080,620],33:[1280,719,1180,650,1110,620]},
    'curb_left':{0:[0,660,300,570,540,515],10:[0,645,330,555,555,510],20:[0,645,315,575,540,540],24:[0,645,315,575,540,540]},
    'curb_right':{0:[1040,719,895,610,835,530],10:[1190,719,1065,620,910,545],20:[1180,719,1025,650,990,600],30:[1280,719,1185,655,1110,620],33:[1280,719,1210,655,1130,620]},
}


def main():
    tree=ET.parse(ROOT/'work/hieu/prelabel_clip_226_model.xml');root=tree.getroot()
    root.find('meta/task/name').text='N99_clip_226_hieu'
    for a in root.findall('track/box/attribute'):
        if a.get('name')=='group':a.text='prohibitory'
    for i,(name,keys) in enumerate(GUIDES.items(),1):
        t=ET.SubElement(root,'track',id=str(i),label='lane' if name.startswith('lane') else 'road_curb',source='manual')
        last=max(keys)
        for f in range(last+2):
            a=max((k for k in keys if k<=f),default=min(keys));b=min((k for k in keys if k>=f),default=max(keys))
            w=(f-a)/(b-a) if b!=a else 0
            pts=(np.array(keys[a])*(1-w)+np.array(keys[b])*w).reshape(-1,2)
            s=ET.SubElement(t,'polyline',frame=str(f),outside='1' if f>last else '0',occluded='0',keyframe='1',z_order='0',points=';'.join(f'{x:.2f},{y:.2f}' for x,y in pts))
            if name.startswith('lane'):
                for k,v in {'position':'L1' if name.endswith('left') else 'R1','style':'solid','color':'white','kind':'single'}.items():ET.SubElement(s,'attribute',name=k).text=v
    out=ROOT/'data/private_draft';out.mkdir(exist_ok=True)
    ET.indent(tree,space='  ');tree.write(out/'N99_clip_226_hieu.xml',encoding='utf-8',xml_declaration=True)
    print('Private v0 draft: 5 tracks; not a final v1 export.')


if __name__=='__main__':main()
