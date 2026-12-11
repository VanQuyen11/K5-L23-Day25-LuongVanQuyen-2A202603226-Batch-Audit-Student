# Quyết định cho 6 lô · Nhóm LuongVanQuyen-2A202603226

Đây là bản tổng hợp số liệu tự động. Cờ script là dấu hiệu cần kiểm tra, chưa phải lỗi được xác nhận. Chưa có đủ quan sát CVAT, QC và đối chiếu Day 24 để khóa/nộp bài. Không ghi nhận thay cho thành viên những việc chưa được xác nhận.

Seed QC: `random.seed("LuongVanQuyen-2A202603226")`. Đã rút 60 box, đã chấm 0 box.

| Lô | Đã chọn QC | Đã chấm | Quyết định tạm | Lý do |
|---|---|---|---|---|
| lo1 | 10 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |
| lo2 | 9 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |
| lo3 | 11 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |
| lo4 | 10 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |
| lo5 | 11 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |
| lo6 | 9 | 0 | Hold | Chưa đủ kiểm tra trực quan và QC |

Giữ đúng luật README: quyết định trên tệp cuối; lỗi lẻ không tự làm lô thành Rework; lô sửa tốt có thể Release. Hold hiện là tạm thời vì chưa đủ chứng cứ. Nếu sửa thêm phải rút và xem lại mẫu theo hash mới; không giữ nhận xét của bản cũ.

Nguồn cuối hiện tại: lo1 dùng `lo1_fixed.json` (chỉ bỏ xe ego); lo2–lo6 dùng `data/lo<n>/prelabel.json`. Các bản thử trong `local/trials/` chưa được nhận làm bản cuối.
