> Cập nhật cuối: bản hiện tại 986 box; xem [rework_report.md](rework_report.md) và [verification.json](verification.md). Các số 1.071/1.055 và nhận xét QC lần trước bên dưới là lịch sử, đã được thay thế cho trạng thái hiện tại.

> Cập nhật lần 2 (12/12/2026): bản hiện tại 1.055 box; QC 60 mẫu gồm 27 có mã lỗi, 16 OK, 17 chưa chốt. Số liệu và thay đổi hiện hành ở [rework_report.md](rework_report.md). Các số liệu cũ bên dưới là lịch sử.

> Cập nhật sau sửa: xem [rework_report.md](rework_report.md) và [decision.md](decision.md). Task 86 hiện còn 1.071 cuboid; QC mới đã xem 60 mẫu. Các số liệu và mô tả chưa sửa ở phần dưới là lịch sử trước đợt sửa này. Tuấn dùng tuankkffdnc@gmail.com.

# Ghi chú script · Nhóm LuongVanQuyen-2A202603226

Đây là bản tổng hợp số liệu tự động. Cờ script là dấu hiệu cần kiểm tra, chưa phải lỗi được xác nhận. Chưa có đủ quan sát CVAT, QC và đối chiếu Day 24 để khóa/nộp bài. Không ghi nhận thay cho thành viên những việc chưa được xác nhận.

## Kết quả chạy

Bản gốc: 1233 cờ kiểm tra. Bản hiện tại: 1059 box đủ điều kiện, 1232 cờ trên 905 box khác nhau. Một box có thể có nhiều cờ, nên số cờ không phải số box lỗi.

| Lô | Cảnh báo script | Kết luận trực quan | Quyết định tạm |
|---|---|---|---|
| lo1 | L-XY, L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo2 | L-NONE | Chưa xác minh lỗi cả lô | Hold |
| lo3 | L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo4 | L-SIZE, L-Z | Chưa xác minh lỗi cả lô | Hold |
| lo5 | L-SIZE | Chưa xác minh lỗi cả lô | Hold |
| lo6 | L-SIZE, L-Z | Chưa xác minh lỗi cả lô | Hold |

## Quy tắc đã triển khai

- L-Z: class có ít nhất 5 box và trung vị đáy lệch tham chiếu trên 0,25 m; luôn xuất thêm mặt đất địa phương và đối chiếu các lô khác.
- L-SIZE: ít nhất 5 box; trung vị một cạnh ngoài Bảng 4.3 và trên 50% box nằm ngoài bảng.
- L-XY: ít nhất 5 box có ≥10 điểm; vector trung vị lệch trên 0,3 m và ≥60% vector nằm trong góc 45° quanh hướng đó.
- L-YAW: ít nhất 5 cặp Cyclist–Car gần nhất trong 8 m; trên 50% cặp lệch trên 135°. Cần ít nhất 2 lượt xem camera để xác nhận. Góc được xử lý theo vòng 0–2π.
- Cờ box E1/E2/E3/E6/E7, số lượng và tỷ lệ theo class × khoảng cách × lô. Không có quy tắc xác nhận E4/E5/E8; thiếu box E5 không thể suy ra chỉ từ các box sẵn có.
- So sánh từng lô với trung vị các lô còn lại có đủ mẫu. Thiếu dữ liệu được ghi null, không biến thành 0 lỗi. Dùng bộ nhớ đệm để tránh đọc/đo lại point cloud.

## Cảnh báo cần bác bỏ hoặc kiểm thêm

lo3/Pedestrian có n=7, đáy trung vị -1.730 m lệch tham chiếu −1,46 m, nhưng đáy trừ mặt đất chỉ 0.005 m. Đây là ví dụ cảnh báo L-Z theo tham chiếu cố định có thể nhầm; chưa được gọi là nhầm đã xác nhận khi chưa soi.

Các lô có Pedestrian rất ít hoặc không có đối chứng Truck/Bus không đủ để quy kết lỗi cả lô chỉ từ kích thước. Tâm điểm bị lệch do che khuất có thể sinh E7; ít điểm có thể do xa/che khuất nên không tự xác nhận E6. Không dùng Car gần nhất làm hướng thật của Cyclist.

## Kiểm lại và tái lập

Các test tổng hợp kiểm tra bình thường, dịch cao 0,6 m, co chiều dài, lệch XY nhất quán, thiếu điểm, lật hướng, góc 359°/1° và class ít mẫu. Lệnh: `$env:PYTHONUTF8='1'; python -m pytest -q`. Kết quả kiểm thử thực tế ghi trong báo cáo nhóm.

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
