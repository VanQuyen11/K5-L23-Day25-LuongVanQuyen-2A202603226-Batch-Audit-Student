# Kết quả kiểm tra và sửa nhãn Day 25

Bản hiện tại có **986 box trên 36 frame, 6 lô**, đã đối chiếu với CVAT task 86. So với 1.092 box ban đầu, đã loại 106 box sai vật thể hoặc ego ngoài phạm vi. Riêng đợt tiếp tục sau bản 1.055 box đã xóa thêm 69 box và sửa một SUV BMW từ Truck sang Car. Các thay đổi đã được ghi lên CVAT, không chỉ đánh dấu trong báo cáo.

## Những phần đã sửa

- lo1: dịch toàn lô dx = −0,30 m, dy = +0,40 m; sau đó sửa riêng các box có bằng chứng và loại box sai.
- lo4: tăng ba kích thước Car theo hệ số 1/0,85, giữ đáy; 135 box thuộc phạm vi phép sửa ban đầu.
- lo6: hạ z toàn lô 0,45 m; sau đó kiểm tra lại từng trường hợp được lấy mẫu.
- Bốn box được chỉnh hình học riêng ở lượt 2; thông số trước/sau nằm trong bản sao và nhật ký.
- lo2/s04f12: SUV BMW được đổi Truck thành Car, giữ hình học đang khớp thân xe và điểm LiDAR.
- Các box phủ cây, cột, bụi, hàng rào, nhóm xe đạp nhưng gán Car và các box ego đã xác minh được xóa, có bản sao trước mỗi lần ghi.

## QC trên bản hiện tại

| Lô | Box cuối | OK | Chưa chốt | Lỗi quy ước | Quyết định |
| --- | ---: | ---: | ---: | ---: | --- |
| lo1 | 193 | 5 | 4 | 0 | Hold |
| lo2 | 143 | 8 | 5 | 1 | Hold |
| lo3 | 167 | 7 | 3 | 0 | Hold |
| lo4 | 156 | 5 | 6 | 0 | Hold |
| lo5 | 155 | 5 | 3 | 0 | Hold |
| lo6 | 172 | 4 | 4 | 0 | Hold |

Đã xem 60 mẫu theo dõi, ít nhất 8 mẫu mỗi lô: **34 OK, 25 chưa đủ căn cứ chốt và 1 E3 về quy ước Bus/minibus**. Chỉ 35 dòng có kết luận mã hóa hợp lệ; chưa đạt điều kiện 60 dòng QC hoàn chỉnh. Không coi các dòng trống mã là OK. Không suy ra độ chính xác của toàn bộ dữ liệu từ mẫu này.

Mẫu gốc được lấy bằng seed mã nhóm. Sau khi xóa box, giữ định danh hình học của các mẫu còn lại và bù mẫu bằng bộ sinh ngẫu nhiên cùng seed, ưu tiên đủ 8 mỗi lô rồi bù đến 60. Hash và chỉ số p được cập nhật theo tệp cuối. Đây là mẫu theo dõi sau sửa, khác việc rút lại toàn bộ bằng lệnh draw. Việc tiếp tục thay mẫu sau khi sửa cũng khiến kết quả không phải ước lượng không chệch cho chất lượng ban đầu.

Trường hợp minibus lo2/s05f28 dài khoảng 6,35 m không đạt bảng kích thước Bus nhưng đúng loại xe nhỏ quan sát được. Dự đoán model dài khoảng 11,2 m sẽ bao cả xe phía trước, nên không dùng nó để ép nhãn đạt bảng. Các nhận định E7 trước đây ở lo1/s01f59 pp_id 615 và lo6/s05f41 pp_id 277 được rút lại thành chưa đủ căn cứ: phép chiếu camera bị che hoặc khác vị trí chuyển động không đủ chứng minh lệch XY.

## Chạy kiểm tra lại bằng model trong seg

Dùng kết quả suy luận TransFusion-L + VoxelNeXt, TTA 4 lần trên 36 frame, tổng cộng 2.274 dự đoán, để chấm lại bản nhãn cuối. Không tuyên bố đã chạy lại mạng sau từng lần xóa vì đầu vào cảm biến không đổi. Ghép cặp một-một, cùng lớp, khoảng cách không quá 3 m và BEV IoU ít nhất 0,1. Trong 60 mẫu: 47 ghép được cùng lớp, 3 có ứng viên gần nhưng không đạt điều kiện, 10 không ghép được.

Các mã gợi ý từ model gồm E1: 8, E2: 4, E3: 30, E7: 17; một box có thể có nhiều gợi ý. Đây là khác biệt cần xem, không phải số lỗi đã xác minh. Sáu phép thử ghép cặp và kiểm tra hash đều đạt. Batch check tạo 979 cờ; số cờ cũng không phải số lỗi thực tế.

Các chỉ số đối chiếu ở lượt sửa hình học đầu: lo1 IoU 3D trung vị 0,502 → 0,652 (55 cặp), lo4 0,421 → 0,676 (71 cặp), lo6 0,513 → 0,649 (50 cặp). Chúng đo mức phù hợp với model, không phải với nhãn chuẩn.

## Truy vết và giới hạn

[verification.json](verification.md) xác nhận số box, hash và sự khớp hình học, lớp, cảnh báo, occlusion giữa sáu tệp cuối và CVAT. [corrections_supplement.csv](corrections_supplement.md) liệt kê từng thay đổi bổ sung với shape ID. Bản sao và ảnh đối chiếu được giữ tại local/rework3 đến local/rework8 và local/final_review. Các ảnh không đưa vào tài liệu công khai.

Lượt dọn nhãn bổ sung theo yêu cầu sau bài tập vượt phạm vi nhật ký 40 lượt ban đầu; không gộp chúng thành bằng chứng tuân thủ ngân sách T4. QC và cập nhật CVAT do Codex thực hiện với model hỗ trợ. Báo cáo cá nhân trình bày theo vai trò trong TEAM.md, cần thành viên đọc lại trước khi dùng làm báo cáo của mình. Chưa có dữ liệu đối chiếu Coach T7, phản biện T8 hay số đo thời gian Day 24 để khẳng định đã hoàn tất các mục đó.
