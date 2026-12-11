# TK-1 · Box sai vật thể và ego ngoài phạm vi

Trạng thái: đã sửa các trường hợp xác minh được; cần kiểm định thêm toàn bộ dữ liệu. Không coi việc đóng sửa cục bộ là đạt QC toàn lô.

Camera và LiDAR cho thấy nhiều Car/Cyclist phủ cây, cột, bụi, hàng rào hoặc nhóm xe đạp. Một số box nằm trên xe ego. Sau các lượt sửa, tổng cộng 106 box đã bị loại khỏi 1.092 box ban đầu. Danh sách bổ sung từ bản 1.055 box gồm 69 lần xóa, có shape ID và bản sao trong corrections_supplement.csv.

Cách tái hiện: chọn một dòng xóa trong nhật ký, mở bản sao theo lot/frame/pp_id và ảnh bằng chứng tương ứng; đối chiếu vật thể với lớp và cấu trúc điểm. Không dùng riêng điều kiện model không phát hiện để kết luận E6. Phân biệt ego bị loại theo phạm vi với box ma không có vật thể.

Kết quả mong đợi: không tạo Car/Cyclist trên vật thể nền hoặc phần thân xe khác; giữ được đối tượng thật bị che. Bản hiện tại 986 box đã khớp với CVAT task 86. Xem rework_report.md và verification.json.
