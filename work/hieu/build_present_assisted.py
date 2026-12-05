"""Five-slide PDF: measured assisted results with explicit validity limits."""
from pathlib import Path
import json
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor,white
R=Path(__file__).resolve().parents[2];state=json.loads((R/'submission/assisted_manifest.json').read_text(encoding='utf-8'))
assert state['n_checked_ai']==70 and state['pending']==0 and state['formal_lab_release'] is False
pdfmetrics.registerFont(TTFont('Arial','C:/Windows/Fonts/arial.ttf'));pdfmetrics.registerFont(TTFont('ArialBold','C:/Windows/Fonts/arialbd.ttf'))
c=canvas.Canvas(str(R/'submission/present.pdf'),pagesize=(960,540));c.setTitle('N99 Day20 - local AI self-review only');c.setAuthor('N99 / AI-assisted evidence summary')
ink=HexColor('#15345b');muted=HexColor('#536375');alert=HexColor('#a12828')
slides=[
 ('Pre-label: review 10 trong 12 track model',[
  'N99 - L2 - 4 thành viên. Phiên b89154a4: 1 overlap + 6 clip riêng, mỗi clip 50 frame.',
  'Kết quả snapshot Task2: accept 1/10 (10%); edit 1/10 (10%); delete 8/10 (80%).',
  'Bổ sung 4 missed: 3 lane dựng lại và biển hạn chế 10 tấn, clip_357 f0-5. Missed không dùng mẫu số 10.',
  'Giữ nguyên model/review; không thay snapshot bằng XML v1 sửa về sau. Review có AI hỗ trợ; cấu hình model gốc chưa được cung cấp để tái lập.'
 ],'Nguồn: prelabel_report.md; XML model/review; session.md','Số liệu được tái tính từ export thật; không giả cấu hình hoặc tốc độ của model.'),
 ('Phân việc và nguồn hỗ trợ nhãn',[
  'Dũng: clip_011/052. Hiếu: Task2, clip_226/357. Huy: clip_164/224, ca biên/CR. Quân: QA theo kế hoạch, chưa xác nhận lượt làm thay.',
  'Có 11 XML: 2 v0 + 9 v1; mỗi file 50 frame. V1 gồm 6 clip riêng, 2 overlap và 1 tham chiếu AI tạm thời.',
  'Đề cho phép 2-3 annotator: chọn bộ chính dung + hieu từ 2 v0 đã có. Không dựng lịch sử v0 Huy sau trao đổi.',
  'V1 dung do trợ lý dựng; gold task54 có nguồn chung với hai v1. KHÔNG phải v1 độc lập hoặc team-gold khách quan do Quân phân xử.'
 ],'Nguồn: TEAM.md; PLAN.md; ANNOTATION_PROVENANCE.md','Video/ảnh ở local, không đưa lên Git. File đầy đủ không đồng nghĩa chất lượng đạt.'),
 ('IAA kỹ thuật: F1 0,0000 → 0,8042',[
  'V0 có 0 cặp khớp; kappa/alpha/CI không xác định. V1 khớp 72/100 track-frame lane và 43/43 biển; lệch lane trung bình 8,0 px.',
  'V1: kappa lane.style/color = 1,000; alpha = 1,000, CI [1,000;1,000]. Nhóm biển chỉ có 1 giá trị nên kappa/alpha không xác định.',
  'ID switch v1: 0/115 track-frame khớp; flicker: 0 ở mỗi bản. Số máy không tự động chứng minh nhãn đúng.',
  'Cùng trợ lý đã xem/sửa các v1: không kết luận CR làm tăng đồng thuận độc lập. CI hẹp không khắc phục thiên lệch nguồn chung.'
 ],'Nguồn: iaa_report.md; 2 XML mỗi vòng, 50 frame; v1 không độc lập','Đo trên XML thật, nhưng đây KHÔNG phải kết quả IAA độc lập của 2 người.'),
 ('10 ca biên, 4 CR nội bộ, 0 Coach duyệt',[
  'Triage: A = 5, B = 4, C = 1. Có 10 ca với clip/frame và Rule ID.',
  'EC-H02 / clip_357 f17 / R-TRK-04: vạch đứt bị model gọi road_arrow. CR-H01 làm rõ phân biệt lane và mũi tên.',
  'CR-H02 / R-TRK-02: chọn chân bó vỉa giáp lòng đường; ngắt đoạn không đủ chứng cứ. CR-H04 / R-TRK-01: nối ID qua 7 frame che chỉ khi xác định cùng vật thể.',
  'Hiếu ủy quyền chốt nội bộ: 2 CR áp dụng, 2 làm rõ; 0 Coach duyệt. Guideline v1 giữ trang v0, thêm 1 trang phụ lục có nguồn ủy quyền.'
 ],'Nguồn: edge_cases.csv; cr_form.csv; changelog.md; QC-AI','Không tự tạo xác nhận Coach hoặc ghi rule mới đã được duyệt.'),
 ('Release kỹ thuật - chỉ lượt tự rà AI',[
  '70 nhãn/7 clip tự rà hình: đã xử lý 23 ca mở, còn 0 pending nội bộ; xuất lại 4 XML. Có 0 kiểm chéo người độc lập, không suy ra tỷ lệ lỗi thực bằng 0.',
  'Sửa bó vỉa 224/226, hộp đèn và lane vàng 164, dựng lại lane giữa 357 theo vạch sơn. QC-AI55 đổi f18 sang f9 vì đoạn bị che đã ngắt.',
  'Gold AI có nguồn chung: F1 tham chiếu dung = 1,0000, hieu = 0,8042. Điểm máy không phải điểm rubric được công nhận; cần QA phân xử độc lập.',
  'Formal lab release = false: gold có nguồn chung, 0 Coach duyệt, exit chưa có xác nhận cá nhân. Privacy lượt 2 còn che thiếu/nhầm, chỉ lưu local.'
 ],'Nguồn: gold_report.md; decision.md; case_adjudications_23.csv','Release của hàm decide chỉ áp dụng QC tự rà AI; chưa chứng nhận điều kiện độc lập của lab.')]
for n,(title,body,source,warning) in enumerate(slides,1):
 c.setFillColor(white);c.rect(0,0,960,540,fill=1,stroke=0);c.setFillColor(ink);c.setFont('ArialBold',27);c.drawString(55,488,title);y=441
 for text in body:
  p=Paragraph(text,ParagraphStyle('p',fontName='Arial',fontSize=17,leading=23,textColor=ink));w,h=p.wrap(850,440);p.drawOn(c,55,y-h);y-=h+17
 assert y>105,(n,y)
 p=Paragraph(warning,ParagraphStyle('w',fontName='Arial',fontSize=13,leading=17,textColor=alert));w,h=p.wrap(850,60);p.drawOn(c,55,89-h)
 c.setFillColor(muted);c.setFont('Arial',10);c.drawString(55,25,source);c.drawRightString(905,25,f'N99 / D20-AI20k / {n}/5');c.showPage()
c.save();print(R/'submission/present.pdf')
