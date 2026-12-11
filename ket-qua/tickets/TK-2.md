# TK-2 · L-SIZE của Car trong lo4

Trạng thái: đã áp dụng phép sửa và xác minh; chưa Release lô vì còn mẫu QC chưa chốt.

Số liệu trước sửa: 135 Car thuộc phạm vi; trung vị kích thước khoảng 3,540 × 1,486 × 1,274 m. Nguồn là báo cáo trước phép sửa, không phải batch_report_sau_sua.json hiện tại.

Phép sửa đã áp dụng: nhân dài/rộng/cao với 1/0,85 và giữ đáy. Đối chiếu camera/LiDAR trên năm box ở các frame của lô; IoU 3D trung vị với model tăng từ 0,421 lên 0,676 trên 71 cặp. Model chỉ là bằng chứng hỗ trợ, không phải nhãn chuẩn.

Cách tái hiện: so sánh lo4_fixed.json trong local/rework/before với bản sau phép scale, kiểm tra đáy giữ nguyên và kích thước theo hệ số. Mở thêm box khác để kiểm tra không bao sang vật thể bên cạnh. Các lần xóa sau đó được ghi riêng; bản cuối lo4 còn 156 box, gồm 125 Car.

Kết quả mong đợi: hình hộp khớp thân xe và đáy không nổi sau khi tăng chiều cao. Không mở rộng phép scale sang lớp khác chỉ vì script có cờ.
