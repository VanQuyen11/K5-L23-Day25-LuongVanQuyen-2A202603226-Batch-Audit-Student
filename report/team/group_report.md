# Báo cáo nhóm · Day 25 · LuongVanQuyen-2A202603226

Lớp L23. Phân công và luân chuyển: [TEAM.md](../../TEAM.md).

Đây là bản tổng hợp số liệu tự động. Cờ script là dấu hiệu cần kiểm tra, chưa phải lỗi được xác nhận. Chưa có đủ quan sát CVAT, QC và đối chiếu Day 24 để khóa/nộp bài. Không ghi nhận thay cho thành viên những việc chưa được xác nhận.

## Kết quả đã có

Kế hoạch đã commit và push trước phân tích ở `4c2b0d5`. Đã đo đủ 6 lô, 1059 box trong 50 m ở bản hiện tại; 1232 cờ trên 905 box. Có 1 lượt mở đã được xác nhận trong nhật ký, còn 39 lượt theo nhật ký; các lượt khác nếu có cần bổ sung. Đã rút 60 box QC nhưng mới có 0 dòng chấm.

| Lô | Cảnh báo script | Kết luận trực quan | Quyết định tạm |
|---|---|---|---|
| lo1 | L-XY, L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo2 | L-NONE | Chưa xác minh lỗi cả lô | Hold |
| lo3 | L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo4 | L-SIZE, L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo5 | L-SIZE | Chưa xác minh lỗi cả lô | Hold |
| lo6 | L-SIZE, L-Z | Chưa xác minh lỗi cả lô | Hold |

| Lô | Class | n ≤50 m | Dài | Rộng | Cao | Đáy | Đáy − đất | n đất | Lệch tâm XY |
|---|---|---|---|---|---|---|---|---|---|
| lo1 | Car | 140 | 4.045 | 1.730 | 1.488 | -1.622 | 0.068 | 130 | 0.207 |
| lo1 | Cyclist | 69 | 1.890 | 0.695 | 1.753 | -1.183 | 0.209 | 67 | 0.284 |
| lo1 | Pedestrian | 9 | 0.879 | 0.815 | 1.724 | -1.140 | 0.125 | 9 | 0.371 |
| lo2 | Car | 61 | 4.386 | 1.827 | 1.559 | -1.753 | 0.079 | 55 | 0.465 |
| lo2 | Truck | 8 | 4.811 | 1.929 | 1.957 | -1.665 | -0.080 | 6 | 0.233 |
| lo2 | Bus | 2 | 9.356 | 2.934 | 3.039 | -1.399 | 0.133 | 2 | 1.001 |
| lo2 | Cyclist | 30 | 1.947 | 0.783 | 1.476 | -1.442 | 0.116 | 28 | 0.079 |
| lo2 | Pedestrian | 13 | 0.720 | 0.703 | 1.665 | -1.407 | 0.169 | 13 | 0.004 |
| lo3 | Car | 138 | 4.019 | 1.737 | 1.495 | -1.719 | 0.049 | 130 | 0.064 |
| lo3 | Cyclist | 38 | 1.888 | 0.710 | 1.741 | -1.546 | 0.065 | 37 | 0.014 |
| lo3 | Pedestrian | 7 | 0.879 | 0.780 | 1.783 | -1.730 | 0.005 | 7 | 0.011 |
| lo4 | Car | 135 | 3.540 | 1.486 | 1.274 | -1.699 | 0.091 | 128 | 0.110 |
| lo4 | Cyclist | 30 | 1.901 | 0.684 | 1.769 | -1.139 | 0.213 | 30 | 0.035 |
| lo4 | Pedestrian | 5 | 0.841 | 0.757 | 1.743 | -1.567 | 0.019 | 5 | 0.047 |
| lo5 | Car | 123 | 4.116 | 1.741 | 1.504 | -1.620 | 0.143 | 114 | 0.044 |
| lo5 | Cyclist | 49 | 1.886 | 0.698 | 1.761 | -1.583 | 0.026 | 49 | 0.021 |
| lo5 | Pedestrian | 10 | 0.982 | 0.717 | 1.758 | -1.333 | 0.494 | 10 | 0.007 |
| lo6 | Car | 128 | 3.992 | 1.721 | 1.496 | -1.230 | 0.518 | 117 | 0.315 |
| lo6 | Cyclist | 59 | 1.865 | 0.665 | 1.749 | -0.890 | 0.555 | 56 | 0.013 |
| lo6 | Pedestrian | 5 | 0.953 | 0.772 | 1.708 | -0.852 | 0.873 | 5 | 0.038 |

## Phép sửa và thử nghiệm

Bản cuối lo1 đã bỏ xe ego s01f29/p18, pp_id 960 theo xác nhận P4. Công cụ sửa lô được dùng nguyên bản; không cần nộp src/fix_lot.py. Hai phép sửa số học lo4/Car và lo6 chỉ nằm trong local/trials; số liệu tốt lên không thay cho xác minh trực quan hoặc đo công sửa với nhãn chuẩn.

## Bằng chứng

- [Kế hoạch](../../ket-qua/audit_plan.md)
- [Ghi chú script](../../ket-qua/script_note.md)
- [Báo cáo lỗi model](../../ket-qua/model_defect_report.md)
- [Quyết định tạm](../../ket-qua/decision.md)
- [Nhật ký mở box](../../ket-qua/audit_log.csv) và [nhật ký sửa](../../ket-qua/fix_log.csv)
- [Slide dự thảo 5 trang](../../ket-qua/present.pdf)

## Ghi nhận quan sát thực tế

Chạy `python scripts/review_boxes.py audit --open` để mở từng frame CVAT trong hàng đợi, nhập mã vai của người thực sự xem và lưu nhận xét. Có thể giới hạn `--lot lo1` và dừng bằng q. Danh sách local/audit_queue_v2.csv chỉ là chọn mẫu, không phải lượt đã mở.

Sau vòng sửa, xuất lại nhãn cuối nếu có thay đổi trong CVAT, chạy báo cáo và rút mẫu QC trên bản mới. Với bản hiện tại, `python scripts/review_boxes.py qc --open` cho nhập nhận xét QC. Script chặn hash cũ và không tự điền OK. Sau khi điền thật, tổng hợp bằng qc_sample.py summary.

## Chưa hoàn thành

T1 thiếu đầu vào Day 24; T4 chưa có đủ lượt xác nhận/xác minh; T6 chưa chấm QC; T7–T8 chưa có đáp án và phản biện. Báo cáo cá nhân được chuẩn bị theo phân công, từng người cần bổ sung trải nghiệm và xác nhận phần việc. Không đặt tag lock-d25 hoặc submit-d25 khi các phần này chưa hoàn thành.

## Tự soát kỹ thuật

Script đã được kiểm tra với dữ liệu tổng hợp. Chạy lại `python -m pytest -q` sau khi chỉnh sửa; kết quả được ghi vào nhật ký tiến độ local. Bộ kiểm tra MSSV được sửa để nhận đúng MSSV có chữ như 2A202603226 và vẫn kiểm tra đủ báo cáo theo danh sách thành viên. Không đổi yêu cầu số box QC hoặc tự điền nhận xét.
