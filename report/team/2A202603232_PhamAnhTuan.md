# Báo cáo cá nhân — Phạm Anh Tuấn

MSSV: 2A202603232 · Vai trò P3 · Tài khoản CVAT: tuankkffdnc@gmail.com

Em phụ trách nhật ký sửa, theo dõi phạm vi kiểm tra và các phiếu lỗi. Theo phân công, em đọc lo5, phụ trách lo3–lo4 ở vòng sửa và xác minh lo1–lo2 ở vòng cuối. Phần em trình bày là cách giữ bằng chứng để mỗi thay đổi đều có thể tra lại.

Trong lần xem lại, nhiều box có kích thước giống xe nhưng lại phủ bụi cây, cột hoặc một nhóm xe đạp. Những box đó đã được loại khỏi dữ liệu sau khi đối chiếu camera và cấu trúc điểm. Các box ego ngoài phạm vi cũng được xóa. Nhóm lưu bản sao trước sửa và ghi shape ID trên CVAT, vì số p trong một frame sẽ thay đổi sau khi xóa.

Từ bộ ban đầu 1.092 box, bản cuối còn 986 box, tức đã loại 106 box. Riêng đợt làm tiếp từ bản 1.055 box đã xóa 69 box và sửa một nhãn Truck thành Car. Nhật ký bổ sung có 70 thay đổi tương ứng, gồm lý do và đường dẫn bằng chứng. Những con số này mô tả thao tác đã thực hiện, không phải số lỗi còn tồn tại trong toàn bộ dữ liệu.

Một điểm em thay đổi trong cách nhìn là không nên giữ box chỉ vì model cũng dự đoán gần đó. Có trường hợp model và nhãn đều phủ vật thể nền. Ngược lại, với xe bị che khuất, không tìm được dự đoán tương ứng cũng chưa đủ để xóa. Các phiếu lỗi vì vậy cần mô tả bối cảnh, điều kiện tái hiện và kết quả mong đợi, tránh chỉ ghi “model sai”.

Em cũng tách lượt sửa bổ sung khỏi nhật ký 40 lượt T4 ban đầu. Nếu gộp tất cả mà vẫn ghi tuân thủ ngân sách thì báo cáo không phản ánh đúng quá trình. Bài học của em là một nhật ký rõ ràng phải cho biết đã sửa gì, dựa vào đâu và có thể khôi phục từ bản nào.

## Exit ticket

1. L-Z của lo6 là sai lệch cao độ theo phạm vi lô; phép sửa đã dùng dz = −0,45 m. Một box ego hoặc box cây sai lớp là lỗi riêng, không chứng minh cả lô bị lệch z.
2. Lo6 có IoU 3D trung vị đối chiếu model từ 0,513 lên 0,649 trên 50 cặp. Cần kiểm tra thêm đáy box với điểm mặt đường trên box khác và giữ bản sao trước sửa để có thể hoàn tác. Không dùng model làm nhãn chuẩn tuyệt đối.
3. Nếu còn 7 box đủ điều kiện, kiểm tra cả 7 rồi giữ Hold. Ghi qc_shortfall trong diagnosis.json và số mẫu thực tế trong decision.md; không điền thêm dòng giả.

Nguồn: [hồ sơ sửa](../../ket-qua/rework_report.md), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md). Ghi chú công cụ và phạm vi báo cáo ở [báo cáo nhóm](group_report.md).
