"""Invalidate stale QC judgments after the annotated input changes."""
from pathlib import Path
import csv,json,subprocess,sys,hashlib,shutil
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R))
from svmlab.gold_compare import build_report
O=R/'data/fix_dung'
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:d=csv.DictReader(f);return list(d.fieldnames),list(d)
def write(p,cols,rows):
 with p.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def main():
 for p in [R/'work/quan/qc2_quan.csv',R/'submission/qc2_sheet.csv',R/'work/hieu/qc_report_partial.md']:
  b=O/('qc_before_repair_'+p.name)
  if not b.exists():shutil.copy2(p,b)
 dest=O/'new_sample.csv';dest.write_text('',encoding='utf-8')
 for clip,start in [('011',11),('052',21)]:
  subprocess.run([sys.executable,str(R/'scripts/qa_helper.py'),'sample-qc','--xml',str(R/f'submission/cvat_export/v1/N99_clip_{clip}_dung.xml'),'--clip','clip_'+clip,'--n','10','--prefix','QC-Q','--start-index',str(start),'--append-to',str(dest)],check=True,capture_output=True)
 fields,fresh=read(dest);assert len(fresh)==20
 hashes={clip:hashlib.sha256((R/f'submission/cvat_export/v1/N99_clip_{clip}_dung.xml').read_bytes()).hexdigest() for clip in ['011','052']}
 for r in fresh:
  r['ambiguous_pending']='yes';r['note']='CHỜ KIỂM CHÉO ĐỘC LẬP BẢN SAU SỬA; AI-assisted repair by Hieu, not independent review; XML SHA256='+hashes[r['clip'][-3:]]
 cols,old=read(R/'work/quan/qc2_quan.csv');byid={r['label_id']:r for r in fresh};quan=[byid.get(r['label_id'],r) for r in old]
 write(R/'work/quan/qc2_quan.csv',cols,quan);write(R/'submission/qc2_sheet.csv',fields,fresh)
 refs={'clip_'+c:R/f'submission/cvat_export/v1/N99_clip_{c}_dung.xml' for c in ['011','052']}
 md,_,qc,d=build_report(None,[],str(R/'submission/qc2_sheet.csv'),refs)
 assert qc.n_checked==20 and qc.ambiguous_pending==20 and qc.major==0 and not qc.unknown_severity
 intro='# QC hiện tại: 20 tọa độ chờ kiểm độc lập sau sửa\n\nCác kết quả 4 lỗi/7 chưa thấy lỗi/9 mơ hồ trước đây thuộc snapshot XML cũ. Sau sửa ID/hình học/lớp, đã rút kết quả cũ và lấy lại 10 tọa độ mỗi clip theo XML mới. Cả 20 dòng đều pending, chưa phải 20 nhãn đã đạt hoặc 20 kiểm chéo hoàn tất. Hàm script đếm 20 dòng hợp lệ về tọa độ, không xác minh người reviewer đã thao tác. Số lỗi ghi nhận hiện bằng 0 chỉ vì chưa có kết quả reviewer mới, không chứng minh không còn lỗi.\n\n'
 (R/'work/hieu/qc_report_partial.md').write_text(intro+md,encoding='utf-8')
 (O/'repair_state.json').write_text(json.dumps({'current_xml_sha256':hashes,'pending_new_qc_rows':20,'independent_qc_completed_on_new_version':0},indent=2))
 print('20 fresh coordinates verified against new XML; all pending independent review; old judgments archived')
if __name__=='__main__':main()
