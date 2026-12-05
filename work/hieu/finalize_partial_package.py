"""Prepare truthful partial submission records. Standard library only."""
from pathlib import Path
import csv,json,sys
R=Path(__file__).resolve().parents[2];sys.path.insert(0,str(R))
from svmlab.gold_compare import build_report

def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:
  d=csv.DictReader(f);return list(d.fieldnames),list(d)
def write(p,fields,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
def main():
 if (R/'data/fix_dung/repair_state.json').exists():raise RuntimeError('XML đã sửa; không áp lại QC snapshot cũ. Xem requeue_repaired_qc.py')
 p=R/'submission/cr_form.csv';fields,rows=read(p)
 specs=[('CR-H01','R-TRK-04','clip_357 f14-24; model road_arrow bám vạch đứt; Task2 có 3 lane dựng lại','Tạo road_arrow khi thấy đầu tên','Vạch đứt bị gán road_arrow','Vạch phân làn không có đầu tên dùng lane, không gán trùng','Chưa có IAA v1 để đo tác động'),
 ('CR-H02','R-TRK-02','clip_226 f13/20/25/30/34; 34 frame curb phải đã rà và sửa','Vẽ biên có bằng chứng, occluded/outside theo mức che','Chưa phân biệt mép sơn và chân bó vỉa','Đề xuất road_curb theo chân giáp lòng đường; phân biệt dải sơn lane độc lập','Cần người khác kiểm hình học; chưa đo sai số với gold'),
 ('CR-H03','R-TRK-03','clip_357 biển cảnh báo f27 còn, f28 ra ngoài ảnh; đã xem toàn khung','outside ở frame đầu không còn thấy vật thể','Jump camera có thể bị diễn giải thành ID switch','Xem frame trước/đúng/sau và toàn khung trước khi xác nhận lỗi; giữ nguyên ngưỡng script','2 track biển cảnh báo đã rà; chưa có thống kê IAA')]
 for cid,rule,evidence,current,problem,proposed,impact in specs:
  if any(r['cr_id']==cid for r in rows):continue
  rows.append(dict(zip(fields,[cid,'N99','hieu (AI-assisted drafting)',evidence,rule,current,problem,proposed,impact,'proposed','Chưa gửi/chưa duyệt; không có phản hồi Coach trong hồ sơ'])))
 write(p,fields,rows)
 p=R/'work/hieu/edge_cases_hieu.csv';fields,edges=read(p)
 for e in edges:
  if e['ec_id']=='EC-H02':e['cr_id']='CR-H01'
 extra=[['EC-H06','clip_226','20','Dải trắng và mặt đứng bó vỉa tạo hai biên khác nhau; 34 frame curb phải được tự rà','Đề xuất chọn chân giáp lòng đường; cần đối chiếu độc lập','B','R-TRK-02','CR-H02','proposed'],['EC-H07','clip_357','27','Hai biển cảnh báo còn thấy f27 và ra khỏi toàn khung f28','outside từ f28, không coi chuyển động camera là ID switch','A','R-TRK-03','CR-H03','proposed']]
 for row in extra:
  if not any(e['ec_id']==row[0] for e in edges):edges.append(dict(zip(fields,row)))
 write(p,fields,edges)
 target=R/'submission/edge_cases.csv';ef,existing=read(target);byid={e['ec_id']:e for e in existing}
 for e in edges:byid[e['ec_id']]=e
 write(target,ef,list(byid.values()))
 fields,quan=read(R/'work/quan/qc2_quan.csv');reviewed=[r for r in quan if r['frame'] and r['track_id'] and r['note'].startswith('AI-assisted review by Hieu for Quan;')]
 assert len(reviewed)==20
 # Keep the 20 unfilled Quan placeholders in work/quan, never count them in submission.
 write(R/'submission/qc2_sheet.csv',fields,reviewed)
 refs={f'clip_{c}':R/f'submission/cvat_export/v1/N99_clip_{c}_dung.xml' for c in ['011','052']}
 md,_,qc,decision=build_report(None,[],str(R/'submission/qc2_sheet.csv'),refs)
 assert qc.n_checked==20 and qc.major==4 and qc.ambiguous_pending==9 and not qc.unknown_severity
 assert decision.verdict=='Kiểm thêm'
 intro='# Báo cáo QC từng phần, chưa phải gold_report toàn nhóm\n\nPhạm vi chỉ clip_011/052 (2/7 clip bắt buộc), chưa có team-gold và không tính F1/kappa với gold. Kết quả trợ lý hỗ trợ Hiếu thay Quân trên nguồn khôi phục đúng metadata; xem recovered_qc_review.md. 20 mẫu gồm 4 lỗi track, 7 chưa thấy lỗi rõ và 9 mơ hồ. Không dùng tỷ lệ lỗi mẫu này suy rộng toàn nhóm.\n\n'
 (R/'work/hieu/qc_report_partial.md').write_text(intro+md,encoding='utf-8')
 (R/'data/recovered_qc/summary.json').write_text(json.dumps({'n_checked':qc.n_checked,'major':qc.major,'pending':qc.ambiguous_pending,'invalid_rows':len(qc.unknown_severity),'decision':decision.verdict,'scope_clips':list(refs)},indent=2),encoding='utf-8')
 print('3 proposed CRs; 20 real reviewed QC rows; 20 unfilled placeholders excluded from submission; script verdict: Kiểm thêm')
if __name__=='__main__':main()
