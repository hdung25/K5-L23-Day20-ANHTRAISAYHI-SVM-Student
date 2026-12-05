"""AI-assisted repairs of the four observed errors; no independent overlap export.

Run in authorized external OpenCV runtime. Historical exports are preserved.
"""
from pathlib import Path
import copy,json,subprocess,xml.etree.ElementTree as E
import numpy as np
R=Path(__file__).resolve().parents[2];O=R/'data/fix_dung';O.mkdir(exist_ok=True)
CIRCLES={0:[850,384,864,397],1:[864,384,880,396],2:[880,382,896,396],3:[898,378,916,394],4:[920,376,940,392],5:[944,372,966,392],6:[974,370,1000,388],7:[1006,364,1034,386],8:[1048,358,1076,384],9:[1094,352,1124,378],10:[1152,344,1186,372],11:[1226,336,1264,370]}
def attrs(s,**values):
 for k,v in values.items():
  a=s.find(f"attribute[@name='{k}']")
  if a is None:a=E.SubElement(s,'attribute',name=k)
  a.text=v
def frame(t,f):return next(s for s in t if s.tag=='box' and int(s.get('frame'))==f)
def box(s):return np.array([float(s.get(k)) for k in ['xtl','ytl','xbr','ybr']])
def setbox(s,b):
 for k,v in zip(['xtl','ytl','xbr','ybr'],b):s.set(k,f'{v:.2f}')
def main():
 for clip in ['011','052']:
  source=R/f'submission/cvat_export/v1/N99_clip_{clip}_dung.xml';backup=O/f'before_{clip}.xml'
  if not backup.exists():
   original=subprocess.run(['git','show',f'8fc94b0:submission/cvat_export/v1/N99_clip_{clip}_dung.xml'],cwd=R,capture_output=True,check=True).stdout
   backup.write_bytes(original)
  tree=E.parse(backup);ts={int(t.get('id')):t for t in tree.getroot().findall('track')}
  if clip=='011':
   old0,old1=copy.deepcopy(ts[0]),copy.deepcopy(ts[1]);ts[0][:]=[];ts[1][:]=[]
   for f in range(11):
    s=copy.deepcopy(frame(old1,f) if f<=6 else frame(old0,f));s.set('frame',str(f));attrs(s,group='information');ts[0].append(s)
   template=old1[0]
   for f,b in CIRCLES.items():
    s=copy.deepcopy(template);s.set('frame',str(f));s.set('outside','0');s.set('occluded','0');setbox(s,[b[0]-2,b[1]-2,b[2]+2,b[3]+2]);attrs(s,group='prohibitory');ts[1].append(s)
   s=copy.deepcopy(ts[1][-1]);s.set('frame','12');s.set('outside','1');ts[1].append(s)
   # Wider context f17/21/25/27/43/44/48 shows these are the bus mirrors,
   # moving rigidly with the same vehicle, not roadside signal housings.
   for tid in [2,3]:tree.getroot().remove(ts[tid])
  else:
   t=ts[0];old=copy.deepcopy(t);anchors={f:box(frame(old,f)) for f in [10,13,15,18]}
   replacement=[]
   for f in range(10,19):
    a=max(k for k in anchors if k<=f);b=min(k for k in anchors if k>=f);w=(f-a)/(b-a) if a!=b else 0
    s=copy.deepcopy(frame(old,10));s.set('frame',str(f));s.set('outside','0');s.set('occluded','0');setbox(s,anchors[a]*(1-w)+anchors[b]*w);attrs(s,color='green');replacement.append(s)
   t[:]=replacement+[s for s in old if int(s.get('frame'))>18]
   # The primary front-facing lamp was duplicated in track2, while track0
   # drifted to the side arm after f34. Keep one physical identity.
   primary=copy.deepcopy(t);late=copy.deepcopy(ts[2]);anchors={int(s.get('frame')):box(s) for s in primary if s.get('outside')=='0' and int(s.get('frame'))<=34}
   anchors.update({int(s.get('frame')):box(s) for s in late if s.get('outside')=='0' and int(s.get('frame'))>=35})
   t[:]=[]
   for f in range(10,43):
    a=max(k for k in anchors if k<=f);b=min(k for k in anchors if k>=f);w=(f-a)/(b-a) if a!=b else 0
    s=copy.deepcopy(primary[0]);s.set('frame',str(f));setbox(s,anchors[a]*(1-w)+anchors[b]*w);attrs(s,color='green');t.append(s)
   s=copy.deepcopy(t[-1]);s.set('frame','43');setbox(s,[1238,140,1279,292]);t.append(s)
   s=copy.deepcopy(t[-1]);s.set('frame','44');s.set('outside','1');t.append(s)
   # Small repeater is distinct. Its green pixels were directly inspected
   # at native coordinates f34..42, not inferred from the yellow column.
   repeat={34:[942,382,955,412],35:[954,383,968,414],36:[971,383,985,416],37:[990,383,1006,417],38:[1013,383,1029,419]}
   old3=copy.deepcopy(ts[3]);ts[3][:]=[]
   for f in range(34,43):
    s=copy.deepcopy(old3[0] if f<39 else frame(old3,f));s.set('frame',str(f));s.set('outside','0');s.set('occluded','0')
    if f in repeat:setbox(s,repeat[f])
    attrs(s,color='green');ts[3].append(s)
   s=copy.deepcopy(ts[3][-1]);s.set('frame','43');s.set('outside','1');ts[3].append(s)
   for tid in [1,2,4]:tree.getroot().remove(ts[tid])
   ts[3].set('id','1');ts[5].set('id','2')
   # The left signal remains visible after the old model stopped at f41.
   # Native f36..46 crops establish the missing frame and actual exit.
   far={36:[544,345,566,383],37:[525,342,548,386],38:[505,338,532,385],39:[478,332,509,382],40:[440,326,476,380],41:[403,315,439,373],42:[350,309,389,368],43:[270,290,317,359],44:[167,282,216,349],45:[0,255,73,333]}
   template=copy.deepcopy(ts[5][0]);ts[5][:]=[]
   for f,b in far.items():
    s=copy.deepcopy(template);s.set('frame',str(f));s.set('outside','0');setbox(s,b);attrs(s,color='red' if f==45 else 'unknown');ts[5].append(s)
   s=copy.deepcopy(ts[5][-1]);s.set('frame','46');s.set('outside','1');ts[5].append(s)
  E.indent(tree,space='  ');tree.write(O/f'N99_clip_{clip}_dung.xml',encoding='utf-8',xml_declaration=True)
 print('011: consistent sign identities/groups. 052: continuous primary lamp through f43, repeater f34-42, removed duplicate/board/store-logo tracks. Independent re-review required.')
if __name__=='__main__':main()
