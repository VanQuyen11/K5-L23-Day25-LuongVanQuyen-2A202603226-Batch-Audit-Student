# Quyết định sau kiểm tra lại

Giữ **Hold cho cả 6 lô**. Các lỗi xác minh được đã được sửa trực tiếp, nhưng mẫu theo dõi còn 25 trường hợp chưa chốt và một minibus chưa thống nhất quy ước lớp/kích thước. Chưa đủ căn cứ Release; cũng chưa đủ bằng chứng để kết luận mọi lô đều có lỗi hệ thống mới.

| Lô | Box cuối | OK | Chưa chốt | Lỗi quy ước | Quyết định |
| --- | ---: | ---: | ---: | ---: | --- |
| lo1 | 193 | 5 | 4 | 0 | Hold |
| lo2 | 143 | 8 | 5 | 1 | Hold |
| lo3 | 167 | 7 | 3 | 0 | Hold |
| lo4 | 156 | 5 | 6 | 0 | Hold |
| lo5 | 155 | 5 | 3 | 0 | Hold |
| lo6 | 172 | 4 | 4 | 0 | Hold |

Nguồn dữ liệu: 986 box, 36 frame; CVAT task 86 và sáu tệp lo*_fixed.json đã khớp. Mẫu ban đầu dùng `random.seed("LuongVanQuyen-2A202603226")`. Sau sửa giữ các mẫu còn tồn tại, bù mẫu bằng seed đó và cập nhật hash. Đây là mẫu theo dõi, không phải lần draw nguyên trạng mới.

60 mẫu đã được xem, nhưng chỉ 35 dòng chốt mã (34 OK, 1 E3); 25 dòng để trống mã có lý do, không tính đạt QC. Nguyên nhân giữ Hold hiện tại thuộc **quy trình**: thiếu bằng chứng kết luận cho các mẫu che khuất/điểm thưa và thiếu thống nhất quy ước minibus. Điều này không phủ nhận các lỗi nhãn cụ thể đã sửa.

Điều kiện xem xét Release: chốt hình học/lớp cho các mẫu còn mở bằng bằng chứng đủ rõ, thống nhất quy ước minibus, hoàn thành số dòng QC hợp lệ và kiểm tra lại trên bản cuối. Không tự kéo dài minibus theo model để đạt bảng.

Xem [báo cáo sửa](rework_report.md), [QC](qc.csv), [kiểm chứng](verification.md). Không ghi nhận thay đổi quyết định sau phản biện khi chưa có biên bản phản biện.
