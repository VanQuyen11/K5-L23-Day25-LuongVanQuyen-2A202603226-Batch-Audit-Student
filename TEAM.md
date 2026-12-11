# TEAM · Day 25

- Mã nhóm: LuongVanQuyen-2A202603226
- Lớp: L23
- Số thành viên: 4


## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603253 | Nguyễn Thảo Linh | P1 | Kế hoạch kiểm định, mã lỗi, luật quyết định, nguyên nhân gốc; nhắc giờ và điều phối đổi vòng |
| 2A202603254 | Phạm Việt Hoàng | P2 | Viết và chạy `src/batch_checks.py`, sử dụng `scripts/fix_lot.py`, tổng hợp báo cáo trước/sau sửa và ghi chú script |
| 2A202603232 | Phạm Anh Tuấn | P3 | Nhật ký mở box và sửa, theo dõi ngân sách 40 lượt, báo cáo lỗi model, ít nhất 3 phiếu lỗi; kiểm tra tên tệp nộp |
| 2A202603226 | Lương Văn Quyến | P4 | Điều phối QC ≥ 60 box và ≥ 8 mỗi lô, tổng hợp `qc.csv`, `decision.md`, `diagnosis.json`; tổng hợp slide |

## Chia vòng

T4 thực hiện 3 vòng. Mỗi vòng bao phủ đủ 6 lô; mỗi lô có 3 người khác nhau lần lượt đọc báo cáo, mở box và sửa, rồi xác minh sau sửa.

| Vòng | P1 · Nguyễn Thảo Linh | P2 · Phạm Việt Hoàng | P3 · Phạm Anh Tuấn | P4 · Lương Văn Quyến |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3, lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3, lo4 |

### Công việc từng vòng

1. **Vòng 1 — Đọc báo cáo script:** đọc `batch_report.json` và `flags.csv` nếu có; ghi class nghi lỗi, mã lỗi, số liệu, frame/box cần xem và lý do chọn. Bàn giao nhận định cho người làm vòng 2 của lô đó.
2. **Vòng 2 — Mở box và sửa:** kiểm tra nhận định trên CVAT, ghi từng lượt mở bằng mã vai của mình trong `audit_log.csv`; khi nghi lỗi cả lô, mở thêm tối đa 3 box để xác nhận. Nếu đủ bằng chứng, sửa đúng phạm vi, lưu `lo<n>_fixed.json` và ghi tham số, lý do, chỉ số trước/sau vào `fix_log.csv`. Bàn giao bản cuối và các box đã xem cho người làm vòng 3.
3. **Vòng 3 — Xác minh sau sửa:** với lô đã sửa, mở ít nhất 2 box khác các box dùng để xác nhận lỗi, kiểm tra bản sửa và số liệu trong `batch_report_sau_sua.json`; ghi lượt mở vào `audit_log.csv`. Với lô giữ nguyên, kiểm tra lại bằng chứng không sửa. Bàn giao kết quả xác minh và vấn đề còn lại cho người tổng hợp QC, quyết định.

Khi đổi vòng, người phụ trách sang máy giữ task của lô được giao; không tạo lại task gốc. Mọi lượt mở trong T4, kể cả xác minh, đều tính vào ngân sách 40 lượt của cả nhóm. QC ở T6 là lượt kiểm tra riêng.

## Phụ trách công việc

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Nguyễn Thảo Linh |
| Phụ trách script: `batch_checks.py`, `fix_lot.py`, báo cáo trước/sau sửa | P2 · Phạm Việt Hoàng |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Phạm Anh Tuấn |
| Phụ trách QC: điều phối xem mẫu, `qc.csv`, `decision.md`, `diagnosis.json` | P4 · Lương Văn Quyến |
| Nhắc giờ và điều phối đổi vòng | P1 · Nguyễn Thảo Linh |
| Kiểm tra tên tệp và danh sách hồ sơ nộp | P3 · Phạm Anh Tuấn |
| Tổng hợp 5 slide trình bày | P4 · Lương Văn Quyến; cả nhóm cung cấp số liệu và phản biện |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

Cả nhóm cùng thực hiện T1, xem mẫu QC theo lô được giao và hoàn thành báo cáo nhóm. Mỗi người tự viết báo cáo cá nhân tại `report/team/<MSSV>_<HoTen>.md`, gồm phần việc và ba câu exit ticket.
