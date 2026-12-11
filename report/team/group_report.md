# Báo cáo nhóm — Day 25: Batch Audit

Nhóm LuongVanQuyen-2A202603226, lớp L23 gồm Nguyễn Thảo Linh, Phạm Việt Hoàng, Phạm Anh Tuấn và Lương Văn Quyến. Mục tiêu của nhóm là tìm đúng phạm vi lỗi, sửa nhãn có căn cứ và kiểm tra lại bản cuối trước khi đưa ra quyết định.

## Phân công và dữ liệu

Linh phụ trách kế hoạch và luật quyết định; Hoàng phụ trách script và số liệu trước/sau; Tuấn phụ trách nhật ký sửa và phiếu lỗi; Quyến phụ trách QC và tổng hợp. Phân công các vòng được giữ trong [TEAM.md](../../TEAM.md). Trên CVAT có một task 86, sáu job: Hoàng nhận lo1–lo2, Tuấn lo3–lo4, Quyến lo5, Linh lo6. Tuấn dùng tài khoản tuankkffdnc@gmail.com; các tài khoản thành viên còn lại có quyền maintainer trong tổ chức lbx.

Dữ liệu gồm 6 lô, 36 frame LiDAR và 252 ảnh camera. Nhóm dùng camera, đám mây điểm và kết quả TransFusion-L + VoxelNeXt trong seg để đối chiếu. Kết quả model là nguồn tham khảo; điểm confidence cao không thay thế việc xác minh vật thể.

## Cách sửa và kết quả

Ba phép sửa theo phạm vi đã áp dụng là dịch XY của lo1, khôi phục kích thước Car ở lo4 và hạ z của lo6. Sau đó tiếp tục kiểm tra từng box, chỉnh riêng bốn box có đủ căn cứ, sửa một SUV BMW từ Truck sang Car, xóa các box sai vật thể và ego ngoài phạm vi. Mỗi lượt đều lưu bản sao trước sửa và đọc lại CVAT sau khi cập nhật.

Bản đầu có 1.092 box, bản cuối còn **986 box**; tổng cộng 106 box bị loại. Đợt làm tiếp từ bản 1.055 box đã xóa 69 box và sửa một nhãn lớp. Số cuối theo lô là lo1: 193, lo2: 143, lo3: 167, lo4: 156, lo5: 155, lo6: 172. Sáu tệp nhãn và CVAT khớp hình học, lớp, cảnh báo và occlusion.

Trong mẫu theo dõi 60 box, có 34 OK, 25 chưa đủ căn cứ chốt và một trường hợp E3 về minibus. Chỉ 35 dòng đã chốt mã, nên chưa đạt yêu cầu 60 dòng QC hoàn chỉnh. Nhóm giữ Hold cho sáu lô. Việc sửa được nhiều box không có nghĩa toàn bộ nhãn đã đạt chất lượng.

## Một số điều rút ra

Kết quả đối chiếu model cải thiện sau các phép sửa: IoU 3D trung vị lo1 từ 0,502 lên 0,652, lo4 từ 0,421 lên 0,676, lo6 từ 0,513 lên 0,649. Đây là chỉ số với model, không phải độ chính xác với nhãn chuẩn. Khi chấm lại bản cuối, 47/60 mẫu ghép được cùng lớp; các gợi ý E1–E7 vẫn cần kiểm tra thực tế.

Minibus dài khoảng 6,35 m là ví dụ cần đọc cả hình ảnh lẫn quy tắc. Kéo box lên khoảng 11,2 m theo model sẽ bao xe phía trước. Nhóm giữ kích thước quan sát được và ghi rõ vấn đề quy ước thay vì sửa để vượt kiểm tra tự động. Tương tự, box bị xe gần che khuất không thể kết luận lệch XY chỉ bằng một ảnh chiếu.

Sau khi xóa box, số p có thể thay đổi. Nhóm giữ danh tính hình học của mẫu còn lại, bù mẫu có seed và cập nhật hash. Mẫu này phục vụ theo dõi sau sửa, không được dùng làm ước lượng chất lượng ngẫu nhiên nguyên trạng. Lượt sửa bổ sung cũng nằm ngoài ngân sách 40 lượt T4 ban đầu.

## Hồ sơ bàn giao

- [Kết quả sửa và giới hạn](../../ket-qua/rework_report.md), [nhật ký bổ sung](../../ket-qua/corrections_supplement.md).
- [QC hiện tại](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md), [kiểm chứng đồng bộ](../../ket-qua/verification.md).
- [Slide trình bày](../../ket-qua/present.pdf).
- Báo cáo cá nhân: [Linh](2A202603253_NguyenThaoLinh.md), [Hoàng](2A202603254_PhamVietHoang.md), [Tuấn](2A202603232_PhamAnhTuan.md), [Quyến](2A202603226_LuongVanQuyen.md).

Ghi chú phương pháp: thao tác QC, sửa dữ liệu và soạn báo cáo có Codex hỗ trợ theo yêu cầu của nhóm. Các báo cáo cá nhân là bản dự thảo theo vai trò, không phải xác nhận mỗi người đã trực tiếp thực hiện mọi thao tác ghi trong hồ sơ. Chưa có biên bản T7–T8 và số đo thời gian Day 24; không tự bổ sung thành tích hoặc kết quả phản biện chưa có.
