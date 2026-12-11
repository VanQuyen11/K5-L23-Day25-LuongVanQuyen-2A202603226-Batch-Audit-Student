# TK-3 · L-Z của lo6

Trạng thái: đã hạ z và xác minh; còn trường hợp che khuất cần chốt QC.

Dấu hiệu trước sửa: Car có đáy trung vị khoảng −1,230 m; sai lệch so với ước lượng mặt đất khoảng 0,518 m trên 117 box có ước lượng. Đây là số liệu lịch sử trước sửa.

Phép sửa đã áp dụng là dz = −0,45 m trên 192 box của lo6 tại thời điểm thực hiện. Đối chiếu năm box trên camera/LiDAR; IoU 3D trung vị với model tăng từ 0,513 lên 0,649 trên 50 cặp. Sau các lượt sửa lẻ và xóa box sai, lo6 hiện còn 172 box.

Cách tái hiện: dùng bản sao local/rework/before và nhật ký fix_log.csv; so sánh z, kiểm tra chiều cao và yaw không bị đổi do phép dịch z. Kiểm tra điểm mặt đường gần đối tượng, tránh lấy bụi, vỉa hè hoặc một xe khác làm mặt đất.

Kết quả mong đợi: đáy phù hợp bề mặt đỡ đối tượng trên các frame khác nhau. Không tiếp tục hạ toàn lô theo mọi giá trị ground-gap âm/dương do script sinh, vì ước lượng đất có thể sai ở vùng che khuất.
