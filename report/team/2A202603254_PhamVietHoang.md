# Báo cáo cá nhân — Phạm Việt Hoàng

MSSV: 2A202603254 · Vai trò P2 · Nhóm LuongVanQuyen-2A202603226

Em phụ trách phần script và tổng hợp số liệu trước/sau sửa. Phân công các vòng của em là đọc lo3–lo4, phụ trách sửa lo1–lo2 và xác minh lo6. Trong báo cáo này, em tập trung giải thích cách dùng kết quả kiểm tra tự động để hỗ trợ sửa nhãn.

Ở lo4, kích thước Car bị nhỏ có hệ thống. Nhóm áp dụng hệ số 1/0,85 cho dài, rộng và cao, đồng thời giữ đáy box để tránh làm xe nổi lên sau khi tăng chiều cao. Phạm vi phép sửa ban đầu là 135 Car. Cách này khác việc tăng kích thước toàn bộ các lớp chỉ vì báo cáo có nhiều cờ.

Một trường hợp cụ thể ở lo2/s04f12 là SUV BMW được gán Truck. Hình ảnh cho thấy đây là ô tô con, còn box đã khớp với thân xe và LiDAR. Nhãn được đổi sang Car và giữ hình học. Qua đó em thấy kiểm tra lớp phải đi cùng kiểm tra kích thước: không nên sửa hình học chỉ để phù hợp lớp đang bị gán sai.

Batch check trên bản 986 box tạo 979 cờ. Em không dùng con số này làm số lỗi còn lại vì một box có thể sinh nhiều cờ và một số điều kiện chỉ là nghi vấn. Ví dụ minibus dài 6,35 m nằm ngoài bảng Bus nhưng kéo dài theo dự đoán khoảng 11,2 m sẽ bao cả xe phía trước. Cờ E3 ở đây cần được giải thích bằng quy ước lớp và hình ảnh thực tế.

Kết quả chấm lại bằng model ghép được 47/60 mẫu cùng lớp; 3 mẫu có ứng viên gần nhưng không đạt điều kiện, 10 mẫu không ghép được. Việc không ghép được không đồng nghĩa phải xóa nhãn. Điều em rút ra là script giúp thu hẹp chỗ cần xem, còn quyết định sửa phải dựa trên bằng chứng phù hợp với chính đối tượng đó.

## Exit ticket

1. L-SIZE là lỗi kích thước lặp lại trong phạm vi lớp/lô. Ở lo4, trung vị Car trước sửa khoảng 3,540 × 1,486 × 1,274 m, phạm vi 135 box. Một Car nhỏ riêng lẻ chưa đủ kết luận cả lớp bị scale sai.
2. Lo4 có IoU 3D trung vị đối chiếu model từ 0,421 lên 0,676 trên 71 cặp. Em dùng chỉ số cùng hình ảnh đáy và biên thân xe để đánh giá, rồi xem box khác trên frame khác. Nếu phép sửa làm đáy nổi hoặc lấn sang vật khác thì cần hoàn tác dù trung vị tăng.
3. Lô chỉ còn 7 box đủ QC phải xem đủ 7 và giữ Hold. Ghi qc_shortfall trong diagnosis.json, giải thích số lượng và quyết định trong decision.md; không nhân bản mẫu để đủ tám.

Nguồn: [hồ sơ sửa](../../ket-qua/rework_report.md), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md). Ghi chú công cụ và phạm vi báo cáo ở [báo cáo nhóm](group_report.md).
