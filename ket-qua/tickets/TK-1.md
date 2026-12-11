# TK-1 · Box xe ego ngoài phạm vi gán nhãn

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** chưa chốt; cần reviewer đánh giá
- **Trạng thái:** mở, chưa có ý kiến Coach
- **Kiểu:** box thừa do phạm vi gán nhãn; có vật thật là xe ego, chưa ép vào mã E6 vốn mô tả box ma
- **Hiện tượng và tác động:** 1 box Car trong tổng 220 box gốc; sau bỏ còn 219 box toàn lô
- **Bằng chứng:** P4 xác nhận trong trao đổi ngày 2026-12-11: xe ego không cần label. Đối chiếu annotation task 41/job 51 thấy thiếu đúng box này; các box khác có cùng hình học.
- **Ví dụ:** s01f29 / p18 trong JSON gốc / pp_id 960
- **Đề nghị:** Làm rõ vùng loại trừ và chính sách gán nhãn xe ego trong tiền xử lý; kiểm lại theo phạm vi dự án.
- **Đã làm:** Đã bỏ đúng pp_id 960 trong lo1_fixed.json; chưa xác minh trực quan 2 box khác.
