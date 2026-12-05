"""Follow-up from assisted review, not an independent annotator export."""
from pathlib import Path
import xml.etree.ElementTree as E
import cv2,numpy as np
R=Path(__file__).resolve().parents[2];O=R/'data/local6';O.mkdir(exist_ok=True)
LANE={0:[[0,709],[200,650],[400,585],[600,529]],5:[[0,717],[200,650],[400,585],[600,525]],10:[[0,694],[200,633],[400,568],[560,524]],15:[[0,676],[180,620],[360,567],[535,532]],18:[[0,637],[170,590],[340,548],[470,526]]}
CURB={0:[[0,610],[200,576],[400,542],[560,521]],5:[[0,616],[200,578],[400,543],[570,520]],10:[[0,611],[180,578],[370,545],[530,520]],15:[[0,593],[160,568],[350,541],[510,520]],18:[[0,591],[150,565],[300,543],[445,520]]}
def interp(keys,f):
 a=max(k for k in keys if k<=f);b=min(k for k in keys if k>=f)
 w=(f-a)/(b-a) if b!=a else 0
 return np.array(keys[a])*(1-w)+np.array(keys[b])*w
def main():
 tree=E.parse(R/'submission/cvat_export/v1/N99_clip_226_hieu.xml');ts={int(t.get('id')):t for t in tree.getroot().findall('track')};cap=cv2.VideoCapture(str(R/'data/clips_blurred_local3/clip_226.mp4'));tiles=[]
 for f in range(19):
  cap.set(1,f);ok,im=cap.read();assert ok
  for tid,guide in [(1,LANE),(3,CURB)]:
   s=next(s for s in ts[tid] if int(s.get('frame'))==f);p=interp(guide,f);s.set('points',';'.join(f'{x:.2f},{y:.2f}' for x,y in p))
   if f>=11:s.set('occluded','1')
   cv2.polylines(im,[np.rint(p).astype(np.int32)],False,(0,255,255) if tid==1 else (255,255,0),1)
  tile=im[470:720,:650].copy();cv2.putText(tile,f'f{f}: yellow lane / cyan curb',(5,20),0,.5,(0,0,255),1);tiles.append(tile)
 for page in range(4):cv2.imwrite(str(O/f'left_{page}.jpg'),np.vstack(tiles[page*5:(page+1)*5]))
 E.indent(tree,space='  ');tree.write(O/'N99_clip_226_hieu.xml',encoding='utf-8',xml_declaration=True)
 print('19 frames of 2 tracks revised; visual review required')
if __name__=='__main__':main()
