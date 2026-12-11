# Báo cáo lỗi model · Nhóm LuongVanQuyen-2A202603226

Đây là bản tổng hợp số liệu tự động. Cờ script là dấu hiệu cần kiểm tra, chưa phải lỗi được xác nhận. Chưa có đủ quan sát CVAT, QC và đối chiếu Day 24 để khóa/nộp bài. Không ghi nhận thay cho thành viên những việc chưa được xác nhận.

## Tóm tắt

Đã đo đủ sáu lô. lo4/Car có kích thước nhỏ, lo6 có đáy box cao; đây là hai giả thuyết ưu tiên kiểm tra. P4 xác nhận đã xóa một box xe ego ở lo1/s01f29, pp_id 960, vì nằm ngoài phạm vi gán nhãn. Không tự quy kết đó là vật không tồn tại.

## Class × khoảng cách × lô

Bảng là tỷ lệ cờ tự động, không phải tỷ lệ lỗi xác nhận bằng nhãn chuẩn. Các mã có thể cùng xuất hiện trên một box.

| Lô | Class | Khoảng cách | n | Box có cờ / n | Cờ theo mã (chưa xác minh) |
|---|---|---|---|---|---|
| lo1 | Car | 0-15m | 28 | 26/28 | E2=8; E6=2; E7=23 |
| lo1 | Car | 15-30m | 55 | 55/55 | E2=18; E3=1; E6=6; E7=48 |
| lo1 | Car | 30-50m | 57 | 52/57 | E2=23; E6=4; E7=43 |
| lo1 | Cyclist | 0-15m | 9 | 9/9 | E1=1; E2=7; E7=8 |
| lo1 | Cyclist | 15-30m | 35 | 34/35 | E1=6; E2=21; E6=2; E7=22 |
| lo1 | Cyclist | 30-50m | 25 | 14/25 | E1=2; E2=7; E6=2; E7=9 |
| lo1 | Pedestrian | 0-15m | 1 | 1/1 | E7=1 |
| lo1 | Pedestrian | 15-30m | 3 | 3/3 | E2=2; E3=1; E6=1; E7=1 |
| lo1 | Pedestrian | 30-50m | 5 | 5/5 | E2=3; E6=1; E7=2 |
| lo2 | Bus | 30-50m | 2 | 2/2 | E3=1; E7=2 |
| lo2 | Car | 0-15m | 17 | 17/17 | E2=1; E7=17 |
| lo2 | Car | 15-30m | 17 | 17/17 | E2=3; E7=17 |
| lo2 | Car | 30-50m | 27 | 24/27 | E2=3; E3=1; E7=23 |
| lo2 | Cyclist | 0-15m | 3 | 1/3 | E7=1 |
| lo2 | Cyclist | 15-30m | 16 | 7/16 | E2=4; E3=4; E7=5 |
| lo2 | Cyclist | 30-50m | 11 | 6/11 | E2=1; E3=4; E7=3 |
| lo2 | Pedestrian | 0-15m | 3 | 1/3 | E2=1 |
| lo2 | Pedestrian | 15-30m | 5 | 0/5 | 0 |
| lo2 | Pedestrian | 30-50m | 5 | 1/5 | E2=1; E6=1 |
| lo2 | Truck | 0-15m | 3 | 2/3 | E7=2 |
| lo2 | Truck | 15-30m | 3 | 3/3 | E2=1; E7=3 |
| lo2 | Truck | 30-50m | 2 | 2/2 | E7=2 |
| lo3 | Car | 0-15m | 31 | 27/31 | E2=3; E3=1; E7=26 |
| lo3 | Car | 15-30m | 43 | 43/43 | E2=5; E6=2; E7=41 |
| lo3 | Car | 30-50m | 64 | 60/64 | E2=22; E6=2; E7=55 |
| lo3 | Cyclist | 0-15m | 9 | 4/9 | E2=4 |
| lo3 | Cyclist | 15-30m | 15 | 9/15 | E1=5; E2=5; E7=1 |
| lo3 | Cyclist | 30-50m | 14 | 8/14 | E1=2; E2=6 |
| lo3 | Pedestrian | 15-30m | 3 | 1/3 | E2=1 |
| lo3 | Pedestrian | 30-50m | 4 | 2/4 | E2=1; E3=1 |
| lo4 | Car | 0-15m | 28 | 28/28 | E2=10; E3=15; E7=27 |
| lo4 | Car | 15-30m | 51 | 50/51 | E2=14; E3=18; E6=4; E7=40 |
| lo4 | Car | 30-50m | 56 | 51/56 | E2=12; E3=15; E6=5; E7=42 |
| lo4 | Cyclist | 0-15m | 4 | 3/4 | E1=1; E2=3 |
| lo4 | Cyclist | 15-30m | 16 | 12/16 | E1=1; E2=10; E7=3 |
| lo4 | Cyclist | 30-50m | 10 | 2/10 | E1=1; E2=1 |
| lo4 | Pedestrian | 15-30m | 2 | 0/2 | 0 |
| lo4 | Pedestrian | 30-50m | 3 | 2/3 | E2=2; E3=1 |
| lo5 | Car | 0-15m | 29 | 28/29 | E2=8; E7=25 |
| lo5 | Car | 15-30m | 36 | 35/36 | E2=13; E6=8; E7=26 |
| lo5 | Car | 30-50m | 58 | 54/58 | E2=15; E6=2; E7=52 |
| lo5 | Cyclist | 0-15m | 4 | 4/4 | E1=1; E2=3; E7=1 |
| lo5 | Cyclist | 15-30m | 24 | 12/24 | E1=2; E2=9; E7=2 |
| lo5 | Cyclist | 30-50m | 21 | 6/21 | E2=6 |
| lo5 | Pedestrian | 0-15m | 2 | 2/2 | E2=2; E3=1 |
| lo5 | Pedestrian | 15-30m | 6 | 3/6 | E2=3; E3=1 |
| lo5 | Pedestrian | 30-50m | 2 | 2/2 | E2=2; E3=1 |
| lo6 | Car | 0-15m | 32 | 32/32 | E2=29; E6=1; E7=26 |
| lo6 | Car | 15-30m | 51 | 51/51 | E2=32; E6=3; E7=43 |
| lo6 | Car | 30-50m | 45 | 45/45 | E2=30; E6=4; E7=40 |
| lo6 | Cyclist | 0-15m | 9 | 9/9 | E1=2; E2=9 |
| lo6 | Cyclist | 15-30m | 31 | 28/31 | E1=7; E2=25; E7=3 |
| lo6 | Cyclist | 30-50m | 19 | 6/19 | E1=1; E2=6 |
| lo6 | Pedestrian | 15-30m | 3 | 2/3 | E2=2 |
| lo6 | Pedestrian | 30-50m | 2 | 2/2 | E2=2 |

## Nguyên nhân gốc

Ngoại trừ phạm vi gán nhãn xe ego được P4 xác nhận, chưa đủ bằng chứng phân biệt lỗi model, cảm biến và quy trình cho các cảnh báo. Quyết định Hold hiện do bước kiểm định chưa hoàn thành; không coi quy trình là nguyên nhân đã chứng minh của sai lệch hình học.

## Đối chiếu Day 24

Chưa có CSV v1, frame được Coach chỉ định và báo cáo lỗi Day 24, nên chưa thể đối chiếu hai điểm yếu cụ thể. Không dùng pre-label của sáu lô thay cho nhãn chuẩn Day 24.

## Chưa kiểm

Chưa xem xác nhận hình học và hướng trên camera cho các cảnh báo cả lô; chưa chấm QC 60 box; chưa có đáp án Coach và phản biện T7–T8.
