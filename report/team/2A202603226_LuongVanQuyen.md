# Báo cáo cá nhân — Lương Văn Quyến

MSSV: 2A202603226 · Vai trò P4 · Nhóm LuongVanQuyen-2A202603226

Em phụ trách tổng hợp QC, quyết định và nội dung trình bày. Theo phân công, em đọc lo6 ở vòng đầu, phụ trách lo5 ở vòng sửa và xác minh lo3–lo4 ở vòng cuối. Phần em chú ý nhất là kết quả QC phải gắn với đúng bản nhãn đang dùng.

Sau mỗi lần xóa, chỉ số p trong frame có thể đổi. Nếu chép nguyên mã lỗi cũ sang tệp mới thì có thể gán nhận xét cho một box khác. Nhóm theo dõi các box còn lại bằng hình học, cập nhật hash của lô và bù mẫu bằng seed mã nhóm. Mẫu cuối có 60 box, ít nhất 8 box mỗi lô. Đây là mẫu theo dõi sau sửa, không phải một lần rút ngẫu nhiên mới để ước lượng chất lượng ban đầu.

Kết quả hiện tại là 34 OK, 25 chưa đủ bằng chứng chốt và một trường hợp E3 liên quan minibus. Như vậy mới có 35 dòng chốt mã hợp lệ; chưa đạt yêu cầu 60 dòng QC hoàn chỉnh. Em giữ Hold cho sáu lô và trình bày rõ số này, dù các lỗi đã xác minh đều đã được sửa trực tiếp chứ không chỉ ghi chú.

Bản cuối có 986 box. Việc đọc lại CVAT xác nhận hình học, lớp, cảnh báo và occlusion khớp với sáu tệp nhãn. Đây là kiểm tra cần thiết để báo cáo không dùng một phiên bản trong khi thành viên mở CVAT lại thấy phiên bản khác.

Điều em rút ra là QC cần phân biệt “đã xem”, “đã kết luận” và “đã sửa”. Một box có thể đã xem nhiều góc nhưng vẫn thiếu bằng chứng vì bị che. Với trường hợp như vậy, ghi chưa chốt chính xác hơn việc điền OK. Phần còn phân vân của em là quy ước minibus và các box bị che khuất; đó là lý do cụ thể để giữ Hold, không phải vì bỏ qua việc sửa.

## Exit ticket

1. L-SIZE của lo4 lặp trên Car trong lô: 135 box thuộc phạm vi, trung vị kích thước trước sửa khoảng 3,540 × 1,486 × 1,274 m. Một box phủ cây là E6 riêng lẻ và không đủ chứng minh L-SIZE.
2. Lo4 có IoU 3D trung vị với model từ 0,421 lên 0,676 trên 71 cặp. Giữ phép sửa khi biên thân xe và đáy box cũng phù hợp hơn, rồi xem box khác ngoài nhóm dùng xác nhận. Hoàn tác nếu tạo ra lệch mới dù chỉ số tổng tăng.
3. Nếu lô chỉ còn 7 box đủ QC, xem hết 7 và giữ Hold; ghi qc_shortfall trong diagnosis.json, đồng thời nêu số mẫu thực tế và lý do trong decision.md.

Nguồn: [hồ sơ sửa](../../ket-qua/rework_report.md), [QC](../../ket-qua/qc.csv), [quyết định](../../ket-qua/decision.md). Ghi chú công cụ và phạm vi báo cáo ở [báo cáo nhóm](group_report.md).
