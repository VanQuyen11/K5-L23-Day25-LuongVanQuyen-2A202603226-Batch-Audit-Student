# TK-2 · Car có kích thước nhỏ trong lo4 — cần xác nhận

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chưa chốt; cần reviewer đánh giá
- **Trạng thái:** mở, chưa có ý kiến Coach
- **Kiểu:** L-SIZE (giả thuyết)
- **Hiện tượng và tác động:** n=135; trung vị 3.540 × 1.486 × 1.274 m; tỷ lệ trong Bảng 4.3=0.0%
- **Bằng chứng:** Nguồn batch_report_sau_sua.json: class_metrics.Car và cross_lot.Car. Chưa xác nhận bằng CVAT; chưa suy ra toàn bộ box đều sai.
- **Ví dụ:** Xem local/audit_queue.csv, các dòng lo4
- **Đề nghị:** Kiểm tra ít nhất 3 box ở các frame khác nhau; chỉ nhận phép sửa sau khi đối chiếu điểm và xác minh box khác.
- **Đã làm:** Đã thử số học hệ số 1,168472, giữ đáy trong local/trials; chưa áp dụng vào bản cuối.
