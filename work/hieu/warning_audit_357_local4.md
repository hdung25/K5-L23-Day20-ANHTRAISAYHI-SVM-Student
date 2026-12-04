# Rà 35 cảnh báo clip_357 — local4

XML task 48/job 47, 13 track, 50 frame. SHA-256 `82d4047cf5b5a4bd076fc507fdb8ad7f86ec2ca659413e4920808d242bd9f5f5`.

Đã xem 35/35 cặp (70 ô có lặp frame), overlay từ XML trên ảnh video đã làm mờ; xem thêm toàn khung f6/7/8/27/28/29 để xét vòng đời. 7 sheet và ảnh toàn khung ở data/local5, không đưa ảnh/video lên Git. Đây là tự rà của trợ lý, không phải QC2 độc lập.

## Kết quả

- 29 ứng viên chuyển động: 11 QCV-21 và 18 QCV-23. Biển báo/đèn vẫn cùng vật thể; mũi tên dịch xuống và lớn lên theo phối cảnh. Các polygon cuối track thu nhỏ khi chỉ còn phần sơn trước nắp capo. Không xác nhận ID switch/geometry jump bất thường tại các cặp đã xem; không suy ra độ chính xác ≤5 px hoặc toàn bộ polygon đạt.
- 2 ứng viên màu: #11 f5 có đèn cảnh báo sáng thật sau f4 tắt; #12 f2 chuyển unknown khi xe máy che, occluded=1 ở f2–4. Không đổi màu chỉ để làm mất cảnh báo. Ảnh làm mờ che thêm một phần đèn trái, nên unknown/occluded giữ nguyên ở các frame đó.
- 4 ứng viên vòng đời: #7/#8 còn thấy f27 và đã ra khỏi toàn khung f28; #11 còn f6, ra ngoài mép phải f7; #12 còn f7, ra ngoài mép trái f8. Ngoài cửa sổ crop cũng đã kiểm toàn khung, không chỉ dựa vào crop đứng yên.
- Tổng 35/35 có quyết định; 0 lỗi xác nhận theo 35 nội dung cảnh báo này. Số máy vẫn 35 vì không sửa ngưỡng hoặc xóa track đúng. Không phải 35 nhãn QC2 đạt, không thay thế gold/IAA và không đưa quyết định Release toàn nhóm.

## Từng cảnh báo

| STT | Mã | Track | Frame | Kết luận | Bằng chứng |
|---:|---|---:|---:|---|---|
| 01 | QCV-21 | #3 | 14 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 0 |
| 02 | QCV-21 | #3 | 15 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 0 |
| 03 | QCV-21 | #3 | 16 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 0 |
| 04 | QCV-21 | #7 | 24 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 0 |
| 05 | QCV-21 | #7 | 26 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 0 |
| 06 | QCV-21 | #7 | 27 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 1 |
| 07 | QCV-21 | #8 | 26 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 1 |
| 08 | QCV-21 | #8 | 27 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 1 |
| 09 | QCV-21 | #12 | 3 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 1 |
| 10 | QCV-21 | #12 | 6 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 1 |
| 11 | QCV-21 | #12 | 7 | Không xác nhận lỗi ID | Cùng biển/đèn, hộp theo chuyển động camera; #12 có che khuất; sheet 2 |
| 12 | QCV-22 | #11 | 5 | Thay đổi có nguyên nhân thật | Đèn phải sáng thật f5–6; sheet 2 |
| 13 | QCV-22 | #12 | 2 | Thay đổi có nguyên nhân thật | Đèn trái bị xe che f2–4, unknown và occluded; sheet 2 |
| 14 | QCV-23 | #4 | 1 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 2 |
| 15 | QCV-23 | #4 | 2 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 2 |
| 16 | QCV-23 | #4 | 3 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 3 |
| 17 | QCV-23 | #4 | 4 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 3 |
| 18 | QCV-23 | #4 | 5 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 3 |
| 19 | QCV-23 | #4 | 6 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 3 |
| 20 | QCV-23 | #4 | 7 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 3 |
| 21 | QCV-23 | #4 | 8 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 4 |
| 22 | QCV-23 | #9 | 37 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 4 |
| 23 | QCV-23 | #9 | 38 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 4 |
| 24 | QCV-23 | #9 | 39 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 4 |
| 25 | QCV-23 | #9 | 40 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 4 |
| 26 | QCV-23 | #9 | 41 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 5 |
| 27 | QCV-23 | #10 | 37 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 5 |
| 28 | QCV-23 | #10 | 38 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 5 |
| 29 | QCV-23 | #10 | 39 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 5 |
| 30 | QCV-23 | #10 | 40 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 5 |
| 31 | QCV-23 | #10 | 41 | Chuyển động/phối cảnh quan sát được | Sơn mũi tên dịch xuống và lớn lên; f8/f41 chỉ còn phần nhìn thấy trước capo; sheet 6 |
| 32 | QCV-24 | #7 | 27 | Kết thúc đúng lúc ra khỏi ảnh | Toàn khung f27→28, biển trên ra ngoài mép phải; sheet 6 |
| 33 | QCV-24 | #8 | 27 | Kết thúc đúng lúc ra khỏi ảnh | Toàn khung f27→28, biển dưới ra ngoài mép phải; sheet 6 |
| 34 | QCV-24 | #11 | 6 | Kết thúc đúng lúc ra khỏi ảnh | Toàn khung f6→7, đèn phải ra ngoài mép phải; sheet 6 |
| 35 | QCV-24 | #12 | 7 | Kết thúc đúng lúc ra khỏi ảnh | Toàn khung f7→8, đèn trái ra ngoài mép trái; sheet 6 |

Không thay XML clip_357 trong vòng này. Guideline/CR/changelog tiếp tục tạm dừng; chưa commit/push.
