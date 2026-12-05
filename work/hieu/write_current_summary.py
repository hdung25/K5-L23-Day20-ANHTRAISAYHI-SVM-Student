"""Keep handoff documents consistent with the measured assisted package."""
from pathlib import Path
import json,csv,hashlib,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[2];O=R/'data/group_completion'
def main():
 if json.loads((R/'submission/assisted_manifest.json').read_text(encoding='utf-8')).get('phase')=='local_cases_closed':
  raise SystemExit('Historical builder disabled: would overwrite resolved cases. See GROUP_COMPLETION_STATUS.md.')
 s=json.loads((O/'assisted_state.json').read_text());assert s['n_checked_ai']==70 and s['pending']==23 and s['decision']=='Hold'
 manifest={k:v for k,v in s.items() if k!='gold_scores_descriptive_only'}
 manifest['validity']='AI assisted, not independent; gold has shared sources; no rubric score claimed'
 manifest['exports']=[]
 for p in sorted((R/'submission/cvat_export').rglob('*.xml')):
  root=E.parse(p).getroot();manifest['exports'].append({'path':p.relative_to(R).as_posix(),'sha256_raw':hashlib.sha256(p.read_bytes()).hexdigest(),'frames':int(root.findtext('meta/task/size')),'task_id':root.findtext('meta/task/id'),'tracks':len(root.findall('track'))})
 (R/'submission/assisted_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 provenance='''# Nguồn nhãn và giới hạn bắt buộc

## Không coi bộ số này là bằng chứng đạt 90% rubric

Hiếu yêu cầu trợ lý hoàn thiện phần còn thiếu. Các XML làm thay và 70 lượt tự rà hình do cùng trợ lý hỗ trợ, KHÔNG phải Dũng/Huy/Quân đã tự thao tác hoặc kiểm chéo độc lập. File đầy đủ và checker chạy thành công không chứng minh điều kiện độc lập/Coach approval.

- Giữ nguyên 2 v0 đã có (dung/hieu), không dựng thêm v0 Huy sau trao đổi. Đề cho phép 2–3 annotator; TEAM/PLAN ghi bộ chính gồm 2 bí danh.
- Giữ nguyên model/review Task2: 1 accept, 1 edit, 8 delete, 4 missed trong 10 ID review.
- Các task v1: clip_011/052 = 49/50 (2/3 track); clip_086/226/357 Hiếu = 46/47/48 (3/6/13 track); clip_164/224 = 51/52 (10/2 track). Có AI hỗ trợ; video phục hồi theo URL/mốc metadata chưa có hash chứng minh giống encode gốc.
- V1 clip_086 dung là task53, trợ lý dựng 2 lane và biển cấm đỗ từ video, bỏ các hộp v0 bám bảng/đèn trang trí. Cùng trợ lý đã xem/sửa Hiếu, nên v1 KHÔNG độc lập. F1 kỹ thuật v0 0,0000 → v1 0,8042 là số thật từ XML, không phải bằng chứng cải thiện do CR hoặc đồng thuận con người.
- team-gold là task54 có tên AI_PROVISIONAL_REFERENCE_NOT_INDEPENDENT. Đây là THAM CHIẾU AI TẠM, chưa được Quân/người khác phân xử: giữ trace lane trái của Hiếu, guide lane phải và hộp biển từ lượt hỗ trợ. F1 so tham chiếu = 1,0000 (dung), 0,8042 (hieu) có thiên lệch nguồn chung. Không dùng điểm F1 do script in ra để tự nhận điểm rubric hoặc chất lượng độc lập.
- QC-AI01..70: đã xem 70 hình mẫu có overlay/crop, 10 mẫu/clip, source là XML hiện tại; mỗi dòng ghi rõ AI IMAGE SELF-REVIEW và hash. Đây là 70 lượt tự rà hình, 0 kiểm chéo người độc lập. 47 mẫu chưa thấy lỗi rõ; 23 mẫu chưa chắc, không ghi đạt. 0 lỗi được gán mã không chứng minh tỷ lệ lỗi thực bằng 0.
- 23 pending gồm 19 mẫu bó vỉa (CR-H02/chân-mép/che), 1 đèn nhìn bên hông tối (QC-AI31), 1 lane vàng mờ/bị che (QC-AI40), 2 lane gần xe che nhưng occluded=0 (QC-AI67/70). Quyết định máy và memo: ⏸ Hold.
- Có 3 CR đề xuất, 0 bằng chứng gửi/duyệt. Guideline v1 giữ nguyên v0; changelog Chưa áp dụng thay đổi. Không có xác nhận Coach được tự tạo.

## Riêng tư và dữ liệu

AI local đã chạy lượt làm mờ đầu cho 4 video phục hồi (200 frame); đã xem thumbnail 100/100 frame của 164/224. Vẫn có bỏ sót/che nhầm (ví dụ che cả biển giao thông ở 164 cuối clip); KHÔNG dùng bản first-pass đó thay video task cuối hoặc chia sẻ như đã sạch. Ba video Hiếu có bản xử lý local riêng, cũng chưa có kiểm riêng tư độc lập. Mọi video/ảnh chỉ lưu local/ignored, không có trong Git.

## Đọc các báo cáo

iaa_report.md và gold_report.md chứa số do script chạy trên export thật. Gold giữ đúng định dạng tự sinh để session verify đối chiếu; giới hạn nguồn chung phải đọc cùng tài liệu này, memo và present.pdf. Không sửa ngưỡng, không tạo số đồng thuận/QC giả, không trình bày machine PASS thành Release.
'''
 (R/'submission/ANNOTATION_PROVENANCE.md').write_text(provenance,encoding='utf-8')
 status='''# Trạng thái nhóm - 05/12/2026

## Đã có trong gói kỹ thuật

- [x] 11 XML bắt buộc theo bộ 2 annotator: 2 v0, 9 v1 (6 clip riêng + 2 overlap + 1 tham chiếu AI); mỗi file 50 frame.
- [x] Model/review và prelabel_report: 1 accept, 1 edit, 8 delete, 4 missed; snapshot frozen giữ nguyên.
- [x] Báo cáo IAA hai vòng và Gold từ script; v1 F1 kỹ thuật 0,8042, không phải phép đo độc lập.
- [x] 70 tọa độ/7 clip đã tự rà hình bằng AI, có hash; 23 pending, 0 kiểm chéo người độc lập.
- [x] Memo ⏸ Hold, 10 ca biên, 3 CR đề xuất, guideline v1 fallback giữ nguyên v0.
- [x] Bộ present.pdf 5 trang và câu trả lời exit/retro dựa trên số liệu, ghi rõ cần thành viên xác nhận.
- [x] AI privacy first-pass cho 4 clip phục hồi; video/ảnh ở local, không đưa vào Git.

## Điều kiện chất lượng chưa hoàn tất

- [ ] Người khác xác nhận/sửa 23 mẫu pending và rà lại 70 mẫu nếu cần kiểm chéo độc lập.
- [ ] Dũng/Hiếu xác nhận quy trình v1 độc lập; Quân/người thay thế phân xử tham chiếu task54. Bản AI hiện tại không đáp ứng tính độc lập dù checker định dạng có thể PASS.
- [ ] Phản hồi thực tế của CR: hiện 0 được duyệt; chưa áp dụng rule mới.
- [ ] Kiểm riêng tư native frame, sửa các vùng che thiếu/che nhầm trước khi dùng/chia sẻ video đã xử lý.
- [ ] Thành viên xác nhận phần tự chấm/retro; chưa giả mạo trải nghiệm hay chữ ký.

Không xác nhận đạt 90% điểm hoặc 90% yêu cầu chất lượng. Đây là bộ kỹ thuật có nguồn hỗ trợ minh bạch; xem submission/ANNOTATION_PROVENANCE.md trước khi đọc điểm/số của script. Kết quả kiểm tra tái lập: RUN_ALL_RESULTS.md.
'''
 (R/'work/hieu/GROUP_COMPLETION_STATUS.md').write_text(status,encoding='utf-8')
 exittext='''# Exit ticket và retro - dữ kiện để thành viên xác nhận

Bản tổng hợp do trợ lý soạn từ kết quả thật; chưa thay lời tự đánh giá/trải nghiệm cá nhân của 4 thành viên. Không tự nhận điểm từ các kết quả không độc lập.

## Ba câu tự chấm

1. **Chỉ số nào thay đổi từ v0 sang v1?** F1 kỹ thuật dung↔hieu: 0,0000 → 0,8042 trên 50 frame. V1 có trợ lý chung nên không kết luận cải thiện đồng thuận độc lập. Lane có 72 track-frame khớp, lệch trung bình 8,0 px; kappa style/color = 1,000, alpha = 1,000 [1,000;1,000] chỉ mô tả cặp hiện tại. Traffic_sign.group không xác định vì 1 nhóm áp đảo; traffic_light không có cặp.
2. **Ca biên nào cần giải thích?** Ví dụ theo vai được giao, không khẳng định đây là lựa chọn cá nhân đã xác nhận:

| Thành viên | Ca có bằng chứng để trình bày |
|---|---|
| Dũng | clip_052 f43/44: đèn vẫn còn một phần rồi ra khỏi ảnh; R-TRK-03. Hai clip riêng sau sửa có 2/3 track, còn 17/6 ứng viên máy. |
| Hiếu | EC-H04, clip_086 f19-25: biển bị che 7 frame; R-TRK-01. Giữ nguyên v0, v1 quay lại cùng ID f26; cần xác nhận cách xử lý che dài. |
| Huy | EC-H06, clip_226 f20: chân bó vỉa khác mép sơn; R-TRK-02, CR-H02 đề xuất; có 19 mẫu bó vỉa còn pending trong QC-AI. |
| Quân | QC-AI67/70, clip_357 f25/f48: endpoint lane gần/xuyên vùng xe che, occluded=0; R-TRK-01. Đây là tự rà AI, chưa phải Quân đã xác nhận. |

3. **Quyết định là gì và căn cứ?** ⏸ Hold: 70 lượt tự rà hình/7 clip, 23 ca mơ hồ, 0 kiểm chéo người độc lập. Phiếu ghi 0 lỗi có mã vì chưa có lỗi được xác nhận; không diễn giải thành tỷ lệ lỗi thực = 0. Tham chiếu gold AI có nguồn chung, chưa phải phân xử khách quan.

## Ba câu retro

1. **Bước nên giữ:** đề xuất giữ snapshot và hash export. 20 tọa độ cũ của 011/052 đã phải lấy lại sau sửa ID/hình học; không tái sử dụng kết quả snapshot cũ.
2. **Nút thắt còn thấy trong hồ sơ:** 23 ca pending, 0 CR duyệt và 0 kiểm chéo người độc lập; không có căn cứ để khẳng định bước nào tốn nhiều phút nhất.
3. **Việc tiếp theo:** đề xuất Quân hoặc người thay thế kiểm 23 ca và phân xử task54; Dũng/Hiếu xác nhận v1 độc lập; Huy/Guideline Owner theo dõi 3 CR. Đây là đề xuất phân công, chưa phải lời hứa hoặc xác nhận của các thành viên.
'''
 (R/'submission/exit_ticket_retro.md').write_text(exittext,encoding='utf-8')
 p=R/'submission/clip_metadata.csv'
 with p.open(encoding='utf-8-sig',newline='') as f:d=csv.DictReader(f);fields=list(d.fieldnames);rows=list(d)
 for row in rows:
  if row['clip_id'] in ['clip_011','clip_052','clip_164','clip_224']:row['blurring']='Video phục hồi theo URL/mốc metadata, giữ private local. Đã chạy AI local face/plate + flow trên 50 frame (first-pass); còn che thiếu/che nhầm, chưa kiểm riêng tư độc lập và chưa xác nhận sạch. Không đưa video/ảnh lên Git.'
 with p.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
 p=R/'work/huy/assisted_drafts/README.md';old=p.read_text(encoding='utf-8');prefix='> SNAPSHOT CŨ: bản nháp 9/2 track trước lần sửa tiếp. Bản hiện tại ở submission/cvat_export/v1 có 10/2 track; xem ANNOTATION_PROVENANCE.md và QC-AI. Không dùng snapshot này làm nguồn QC hiện tại.\n\n'
 if not old.startswith('> SNAPSHOT'):p.write_text(prefix+old,encoding='utf-8')
 (R/'work/quan/AI_QC_HANDOFF.md').write_text('# Bàn giao QA có AI hỗ trợ\n\nPhiếu chính hiện có 70 dòng QC-AI01..70 (10/clip), 23 pending; nguồn và hash ghi từng dòng. Không phải Quân đã làm 70 kiểm chéo. work/quan/qc2_quan.csv là phân công/snapshot cũ, không trộn vào phiếu mới để đếm trùng.\n\nMở các task hiện tại: 011=49, 052=50, 086 tham chiếu AI=54, 164=51, 224=52, 226=47, 357=48. Đối chiếu frame/track trong submission/qc2_sheet.csv. Cần kiểm độc lập và phân xử lại task54 trước khi xem các số Gold là kết quả của nhóm.\n',encoding='utf-8')
 print('Updated evidence, status, exit facts, privacy metadata and QA handoff')
if __name__=='__main__':main()
