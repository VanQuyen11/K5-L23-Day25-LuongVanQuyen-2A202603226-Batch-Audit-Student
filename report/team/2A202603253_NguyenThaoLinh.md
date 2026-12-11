# Báo cáo cá nhân — Nguyễn Thảo Linh

MSSV: 2A202603253 · Vai trò P1 · Nhóm LuongVanQuyen-2A202603226

Phần việc của em là kế hoạch kiểm định, mã lỗi và luật quyết định. Theo bảng phân công, em đọc lo1–lo2 ở vòng đầu, phụ trách lo6 ở vòng sửa và xác minh lo5 ở vòng cuối. Em trình bày kết quả theo hồ sơ chung của nhóm, tập trung vào lý do giữ hay thay đổi nhận định.

Điều em chú ý là phải phân biệt lỗi cả lô với lỗi của một box. Lo1 có dấu hiệu dịch XY nên phép sửa áp dụng cùng một độ dịch trong lô. Ngược lại, một box Cyclist phủ cây cần xử lý riêng; việc đó không chứng minh rằng mọi Cyclist đều bị lệch hoặc sai kích thước. Nếu mở rộng phạm vi sửa quá sớm, những box đúng có thể bị làm sai theo.

Với lo6, nhóm đã hạ z 0,45 m rồi đối chiếu lại điểm mặt đường và thân xe. Với lo5, chưa có đủ căn cứ cho một phép scale chung nên giữ việc sửa ở các trường hợp cụ thể. Các cảnh báo L-SIZE của script là đầu mối để xem tiếp, không tự động trở thành kết luận cuối.

Sau các lượt sửa, bộ nhãn còn 986 box. Mẫu theo dõi có 34 OK, 25 chưa chốt và một minibus vướng quy ước. Em đồng ý giữ Hold vì chưa đủ bằng chứng để Release. Điểm em còn phân vân là cách áp dụng bảng Bus cho minibus dài 6,35 m: ép chiều dài theo bảng sẽ làm box sai với chiếc xe thật. Cần làm rõ quy ước trước khi coi đây là lỗi hình học có thể sửa ngay.

Bài học của em là quyết định phải có phạm vi và điều kiện kiểm chứng. Ghi rõ điều chưa biết giúp người đọc tiếp tục kiểm tra đúng chỗ; không nên dùng một con số tổng để che mất các trường hợp khó.

## Exit ticket

1. Lỗi cả lô lặp lại có hệ thống trong một phạm vi. Ví dụ L-XY của lo1 được sửa dx = −0,30 m, dy = +0,40 m; có thể kiểm tra lại trên nhiều frame. Một box phủ cây là E6 riêng lẻ, không đủ kết luận L-XY.
2. Giữ phép sửa khi vị trí box phù hợp camera/LiDAR hơn và không làm hỏng box khác. Lo1 có IoU 3D trung vị đối chiếu model từ 0,502 lên 0,652 trên 55 cặp. Cần xem thêm box ngoài các box dùng để chọn phép sửa; model chỉ hỗ trợ quyết định hoàn tác hay giữ.
3. Nếu chỉ còn 7 box đủ điều kiện, kiểm tra cả 7, giữ Hold và ghi qc_shortfall trong diagnosis.json, đồng thời ghi số thực tế và lý do trong decision.md.

Nguồn: [hồ sơ sửa](../../ket-qua/rework_report.md), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md). Ghi chú công cụ và phạm vi báo cáo ở [báo cáo nhóm](group_report.md).
