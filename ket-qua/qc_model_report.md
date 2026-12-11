# Đối chiếu model trên bản nhãn cuối

Bản cuối: 986 box; 955 box trong bán kính đánh giá 50 m. Mô hình TransFusion-L + VoxelNeXt trong seg đã suy luận 36 frame với TTA 4 lần, tạo 2.274 dự đoán. Lần chấm cuối dùng lại dự đoán trên cùng dữ liệu cảm biến và ghép với nhãn đã sửa.

Ghép một-một cùng lớp, khoảng cách tâm ≤ 3 m, BEV IoU ≥ 0,1. Trong 60 mẫu theo dõi: 47 matched_same_class, 3 nearby_unmatched, 10 unmatched. Không dùng ứng viên gần không đạt điều kiện để tính độ chính xác. Trên 955 box đủ phạm vi: 498 ghép cùng lớp, 102 có ứng viên gần nhưng không đạt, 355 không ghép.

Model gợi ý E1: 8, E2: 4, E3: 30, E7: 17 trong mẫu; một box có thể nhận nhiều gợi ý. Các số này không phải lỗi xác nhận. Kết quả xem bằng chứng là 34 OK, 25 chưa chốt, 1 E3 về quy ước minibus. Không suy ra accuracy khi thiếu nhãn chuẩn.

Sáu kiểm thử ghép cặp đều đạt: khớp hoàn hảo, không giao nhau, chặn sai lớp, duy nhất một-một, góc vòng và yaw > 90 độ. Hash dữ liệu và định danh QC đều khớp bản cuối. Chi tiết máy đọc giữ ở local/final_review/assessment; dự đoán và nguồn mô hình tại local/model_qc.

Xem [kết quả sửa](rework_report.md), [QC](qc.csv) và [kiểm chứng](verification.md).
