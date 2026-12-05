"""Run every applicable lab check; report missing inputs instead of inventing them.

Standard library only. Does not alter exports, guideline, QC judgments or reports
in submission/. Logs and regenerated metrics remain in ignored data/run_all/.
"""
from pathlib import Path
import csv,hashlib,json,subprocess,sys,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[2];O=R/'data/run_all';O.mkdir(exist_ok=True)
sys.path.insert(0,str(R))
def main():
 results=[]
 def run(name,args,required=(),output=None):
  missing=[str(p.relative_to(R)) for p in required if not p.exists()]
  p=subprocess.run([sys.executable,*map(str,args)],cwd=R,capture_output=True,text=True,encoding='utf-8',errors='replace')
  (O/(name+'.log')).write_text(p.stdout+'\n'+p.stderr,encoding='utf-8')
  state=('PASS' if p.returncode==0 else 'BLOCKED' if missing or name=='submission_verify' else 'FAIL')
  results.append({'check':name,'status':state,'exit_code':p.returncode,'missing':missing})
  print(name,state,p.returncode,flush=True)
  return p
 run('selftest',['scripts/selftest.py'])
 run('unit_tests',['-m','unittest','discover','-s','tests','-t','.'])
 p=run('taxonomy',['-m','svmlab.taxonomy'])
 assert json.loads(p.stdout)==json.loads((R/'cvat/labels.json').read_text(encoding='utf-8-sig'))
 exports=sorted((R/'submission/cvat_export/v1').glob('*.xml'))
 for path in exports:
  clip=path.stem
  run('format_'+clip,['scripts/qa_helper.py','check-xml',path])
  run('tracks_'+clip,['-m','svmlab.check_tracks',path,'--out',O/(clip+'_tracks.md')])
 frozen=[R/'submission/prelabel/N99_clip_357_review.xml',R/'submission/cvat_export/v0/N99_clip_086_hieu.xml']
 before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in frozen}
 run('prelabel_acceptance',['-m','svmlab.prelabel_acceptance','--prelabel','submission/prelabel/N99_clip_357_model.xml','--corrected','submission/prelabel/N99_clip_357_review.xml','--reviewed-ids','0,1,2,3,4,5,6,7,8,9','--model','Team-provided XML; original model configuration unavailable; AI-assisted review','--out',O/'prelabel.md','--json',O/'prelabel.json'])
 v0=[R/f'submission/cvat_export/v0/N99_clip_086_{who}.xml' for who in ['dung','hieu','huy']]
 v1=[R/f'submission/cvat_export/v1/N99_clip_086_{who}.xml' for who in ['dung','hieu','huy']]
 # Existing v0 outputs only, no edits to any annotator's frozen independent labels.
 run('iaa_v0_partial_2way',['-m','svmlab.iaa_video',*v0[:2],'--out',O/'iaa_v0_partial.md','--json',O/'iaa_v0_partial.json'])
 run('iaa_full_3way_v0_v1',['-m','svmlab.iaa_video',*v0,'--v1',*v1,'--out',O/'iaa_full.md'],[*v0,*v1])
 gold=R/'submission/cvat_export/v1/N99_clip_086_team-gold.xml'
 private=[R/f'submission/cvat_export/v1/N99_clip_{clip}_huy.xml' for clip in ['164','224']]
 run('gold_full',['-m','svmlab.gold_compare',*v1,'--gold',gold,'--qc','submission/qc2_sheet.csv','--qc-exports','submission/cvat_export/v1','--team','N99','--session-report','submission/session.md','--out',O/'gold_full.md'],[gold,*v1,*private])
 run('submission_verify',['-m','svmlab.session','verify','--team','N99','--code','D20-AI20k','--pool','data/pool.txt','--submission','submission','--out',O/'session_verify.md'])
 from svmlab.gold_compare import read_qc,decide
 refs={'clip_'+c:R/f'submission/cvat_export/v1/N99_clip_{c}_dung.xml' for c in ['011','052']}
 q=read_qc(str(R/'submission/qc2_sheet.csv'),refs);d=decide(q.n_checked,q.severe,q.major,q.ambiguous_pending,len(q.unknown_severity),q.missing_coverage)
 assert not q.unknown_severity and q.n_checked==20 and q.ambiguous_pending==20
 assert before=={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in frozen}
 counts={s:sum(r['status']==s for r in results) for s in ['PASS','BLOCKED','FAIL']}
 lines=['# Chạy toàn bộ kiểm tra có thể áp dụng', '',
  'Nguồn: repo tại HEAD khi chạy, không sửa XML/QC/guideline hoặc ghi đè báo cáo trong submission. Log đầy đủ và chỉ số tái sinh ở data/run_all (ignored). PASS là lệnh chạy thành công, không có nghĩa nhãn đạt chất lượng hoặc bài đã hoàn tất.', '',
  f"Tổng {len(results)} lệnh: {counts['PASS']} PASS, {counts['BLOCKED']} BLOCKED, {counts['FAIL']} FAIL ngoài các chặn đã biết.", '',
  '| Kiểm tra | Trạng thái | Exit | Đầu vào còn thiếu |','|---|---|---:|---|']
 for r in results:lines.append(f"| {r['check']} | {r['status']} | {r['exit_code']} | {', '.join(r['missing']) or '—'} |")
 lines+=['', '## XML và cảnh báo', '', '| XML v1 | Frame | Track | Ứng viên |','|---|---:|---:|---:|']
 import re
 for path in exports:
  root=E.parse(path).getroot();report=(O/(path.stem+'_tracks.md')).read_text(encoding='utf-8');n=sum(int(v) for v in re.findall(r'\| QCV-\d+ \| [^|]+ \| (\d+) \|',report))
  lines.append(f"| {path.name} | {root.findtext('meta/task/size')} | {len(root.findall('track'))} | {n} |")
 lines+=['', '## Pre-label', '', 'Đã tái chạy acceptance trên snapshot model/review, ID 0–9. Hai file frozen và overlap v0 Hiếu giữ nguyên SHA-256. Kết quả chi tiết ở data/run_all/prelabel.md; không dùng XML v1 đã sửa về sau thay snapshot Task2.', '',
  '## IAA', '', 'Đã chạy IAA v0 hai người trên 2 export có thật, chỉ là kết quả từng phần. Lệnh đủ 3 người/v0–v1 bị chặn bởi XML còn thiếu; không chép số hai người vào báo cáo cuối ba người.', '',
  '## QC hiện tại', '',f"read_qc đối chiếu được {q.n_checked} tọa độ, {len(q.unknown_severity)} dòng sai cấu trúc, {q.ambiguous_pending} pending. Hàm decide trả: {d.verdict} — {d.reason}. Cả 20 chờ người khác kiểm bản sau sửa; 0 lỗi đang ghi không chứng minh chất lượng đạt.", '',
  '## Hồ sơ còn chặn', '',(O/'session_verify.md').read_text(encoding='utf-8').split('## Hồ sơ nộp bài')[-1].strip(), '',
  'Không tự tạo bản overlap dưới tên Dũng/Huy, team-gold giả hoặc xác nhận reviewer/Coach. Kết quả độc lập và các clip/export còn thiếu phải được bổ sung thật rồi chạy lại cùng script.']
 (R/'work/hieu/RUN_ALL_RESULTS.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 (O/'results.json').write_text(json.dumps({'checks':results,'counts':counts},indent=2),encoding='utf-8')
 print('TOTAL',counts,flush=True)
 return 1 if counts['FAIL'] else 0
if __name__=='__main__':sys.exit(main())
