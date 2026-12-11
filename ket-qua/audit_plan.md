# Kế hoạch kiểm định · Nhóm LuongVanQuyen-2A202603226

Kế hoạch T2 được lập trước khi chạy phân tích lỗi trên sáu lô; các ngưỡng dưới đây là quy tắc kiểm định đã chọn trước khi xem kết quả, chưa phải kết luận về lô nào. T1 đang thiếu frame Day 24 và CSV v1 do Coach chỉ định; việc này được ghi riêng, không thay bằng dữ liệu của sáu lô.

## 1. Đầu vào được xem ở T2

Đã chạy `python check_setup.py --data data --counts --cvat-url http://localhost:8080`: môi trường, CVAT và gói sáu lô đều qua kiểm tra. Bảng dưới lấy từ `--counts`, tính mọi box trong JSON gốc; số box đủ điều kiện bán kính ngang 50 m sẽ được tính riêng ở T3.

| Lô | Frame | Car | Truck | Bus | Cyclist | Pedestrian | Tổng box |
|---|---:|---:|---:|---:|---:|---:|---:|
| lo1 | 6 | 142 | 0 | 0 | 69 | 9 | 220 |
| lo2 | 6 | 82 | 11 | 4 | 34 | 14 | 145 |
| lo3 | 6 | 138 | 0 | 0 | 38 | 7 | 183 |
| lo4 | 6 | 135 | 0 | 0 | 30 | 5 | 170 |
| lo5 | 6 | 123 | 0 | 0 | 49 | 10 | 182 |
| lo6 | 6 | 128 | 0 | 0 | 59 | 5 | 192 |
| Tổng | 36 | 748 | 11 | 4 | 279 | 50 | 1092 |

Chỉ dùng danh sách frame và số lượng theo class để soạn kế hoạch. Chưa chạy `batch_checks.py`, chưa dùng nhãn chuẩn hoặc quan sát camera/LiDAR để chọn ngưỡng.

## 2. Giả thuyết và cách bác bỏ

Các giả thuyết áp dụng độc lập cho từng lô, theo từng class trong bán kính ngang 50 m. Class ít hơn 5 box chỉ được ghi là thiếu bằng chứng cho thống kê cả class.

- H1 — `L-Z`: một class có thể bị dịch cao hoặc thấp đồng loạt. Dấu hiệu là trung vị đáy `z - h/2` lệch tham chiếu trên 0,25 m, kèm độ lệch mặt đất quanh box và đối chiếu liên lô. Bác bỏ dấu hiệu nếu độ lệch trung vị không vượt 0,25 m; không xác nhận lỗi cả lô nếu mặt đất địa phương hoặc các lô khác giải thích được sai lệch.
- H2 — `L-SIZE`: một class có thể bị co giãn đồng loạt. Dấu hiệu là trung vị ít nhất một cạnh nằm ngoài Bảng 4.3 và trên 50% box có kích thước ngoài bảng. Bác bỏ dấu hiệu nếu các trung vị đều trong bảng hoặc tỷ lệ ngoài bảng không vượt 50%; kiểm tra thêm tỷ số trung vị với cùng class của các lô khác để tránh coi biến thiên tự nhiên là lỗi cả lô.
- H3 — `L-XY`: một class có thể bị lệch tâm ngang theo cùng một hướng. Dấu hiệu là độ lớn vector trung vị từ tâm box tới tâm điểm bên trong vượt 0,3 m và ít nhất 60% vector lệch có hướng trong phạm vi 45° so với vector trung vị. Chỉ tính box có ít nhất 10 điểm bên trong và cần ít nhất 5 box hợp lệ. Bác bỏ dấu hiệu nếu không vượt các ngưỡng trên; xác nhận còn cần xem box và so với các lô khác vì LiDAR thường chỉ thấy một phía vật.
- H4 — `L-YAW`: Cyclist có thể quay ngược có hệ thống. Ghép với Car gần nhất trong cùng frame, bán kính 8 m; tính góc lệch nhỏ nhất trên vòng 0–2π. Dấu hiệu là trên 50% cặp lệch trên 135°, với ít nhất 5 cặp. Bác bỏ dấu hiệu nếu tỷ lệ không vượt 50%; chỉ xác nhận sau ít nhất 2 lượt xem camera cho thấy hướng thật không khớp nhãn.

## 3. Thống kê sẽ tính

| Chỉ số | Phân nhóm | Đối chiếu | Ngưỡng hoặc cách sử dụng |
|---|---|---|---|
| Số box, trung vị dài/rộng/cao, tỷ lệ trong Bảng 4.3 | Lô × class | Bảng 4.3 và cùng class ở các lô khác | Theo H2; không gộp các class |
| Trung vị đáy box | Lô × class | Car −1,74; Truck −1,65; Bus −1,73; Cyclist −1,56; Pedestrian −1,46 m | Độ lệch trên 0,25 m là cảnh báo sơ bộ |
| Trung vị đáy trừ `ctx.ground_z` | Lô × class | Mặt đất quanh box và các lô khác | Ghi số box có ước lượng mặt đất; trên 0,3 m là dấu hiệu E2 |
| Vector tâm điểm bên trong trừ tâm box | Lô × class | Các lô khác, kiểm tra trực quan | Theo H3; ghi số điểm và số box hợp lệ |
| Tỷ lệ Cyclist ngược hướng so với Car gần nhất | Lô | Các lô có đủ cặp và camera | Theo H4; thiếu cặp không được ghi là không có lỗi |
| Tỷ lệ cờ từng mã E | Lô × class × khoảng cách | Các lô khác | Chia khoảng dưới 15 m, 15–30 m, trên 30–50 m; cờ script chưa phải lỗi đã xác nhận |

So sánh liên lô bằng trung vị chỉ số của các lô còn lại có đủ mẫu. Nếu không có lô đối chiếu đủ mẫu thì ghi rõ hạn chế, không suy ra tỷ lệ đối chiếu bằng 0. Với Truck chỉ có ở lo2 và Bus chỉ có 4 box trong gói, cần đặc biệt tránh kết luận từ so sánh không có đối chứng.

## 4. Ngân sách 40 lần mở box

Bảng là phân bổ dự kiến, không phải nhật ký đã thực hiện. `audit_log.csv` hiện chưa ghi lượt mở nào; nhóm cần bổ sung nếu đã mở trước khi lập kế hoạch. T1 theo hướng dẫn dùng frame Day 24 riêng, nên dự kiến không tiêu ngân sách sáu lô. Nếu T1 có mở box thuộc sáu lô, chuyển lượt từ dự phòng sang cột T1 và ghi thay đổi, giữ tổng tối đa 40.

| Lô | T1 dự kiến | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| Cộng | 0 | 18 | 12 | 10 | 40 |

Seed chọn mẫu: `LuongVanQuyen-2A202603226`. Trong từng lô, chọn trước 1 box cảnh báo mạnh nhất và 2 box ngẫu nhiên ở các frame khác nếu có đủ frame; khi có nhiều cảnh báo, ưu tiên class và mã lỗi cần phân biệt. Lô không có cảnh báo vẫn chọn 3 box ngẫu nhiên. Khi nghi lỗi cả lô, dùng dự phòng để mở thêm tối đa 3 box xác nhận; chỉ dùng khi còn đủ ngân sách và luôn giữ ít nhất 2 lượt xác minh cho mỗi lô đã sửa. Nếu thiếu lượt để xác nhận thì ghi chưa đủ bằng chứng.

Vòng 3 chọn ít nhất 2 box khác các box đã dùng để xác nhận lỗi. Mỗi lần mở, kể cả mở lại, ghi `opened=Y` và mã vai thực tế. Chạy script không tính lượt; QC T6 không tính vào 40.

## 5. Khi nào dừng, sửa và kết luận

- Đọc `evidence`, đối chiếu liên lô và kiểm tra trực quan trước khi sửa cả class. Cần thấy cùng kiểu lệch trên nhiều box ở ít nhất 2 frame; trường hợp ngược hướng phải có ít nhất 2 lượt xem camera xác nhận. Quan sát chưa làm thì ghi chưa kiểm, không suy ra từ cờ script.
- Dừng mở khi đủ bằng chứng cho giả thuyết đang kiểm hoặc khi hết phần ngân sách còn sử dụng được. Không mở quá 40 lượt cho cả nhóm. P3 theo dõi ngân sách; từng reviewer tự ghi lượt của mình.
- Chỉ sửa class hoặc box có bằng chứng; đo tham số từ dữ liệu, không lấy tham số ví dụ trong hướng dẫn. Thử phương án khác vào `local/` trước khi thay bản cuối.
- Sau sửa, chạy lại thống kê, so chỉ số trước/sau và kiểm tra các box khác. Phép sửa làm tệ hơn thì hoàn tác; ghi lý do vào nhật ký sửa.
- Quyết định áp dụng cho tệp cuối: Release nếu đã hết lỗi cả lô; Hold nếu thiếu bằng chứng; Rework nếu còn lỗi cả lô rõ ràng. Lỗi lẻ hoặc sai lệch chung của model được ghi vào báo cáo lỗi model và ticket theo luật README.
- QC T6: rút ít nhất 60 box, mỗi lô ít nhất 8, không trùng, trên phiên bản cuối, bằng mã nhóm làm seed. Lô còn dưới 8 box hợp lệ phải xem hết, chọn Hold và ghi `qc_shortfall` theo hướng dẫn.

## 6. Phân công và kiểm lại quy tắc

Thực hiện các vòng theo `TEAM.md`: P1 tổng hợp kế hoạch; P2 viết script và chạy báo cáo; P3 tổng hợp nhật ký, ngân sách và ticket; P4 tổng hợp QC, quyết định. Mỗi lô qua 3 reviewer khác nhau ở T4.

Các quy tắc được hỗ trợ soạn bằng AI phải kiểm lại bằng dữ liệu tổng hợp có lỗi biết trước, so với công thức trong README, đối chiếu liên lô và quan sát trực tiếp đúng ngân sách. Chỉ đưa số liệu nhãn và tài liệu vào trao đổi; giữ dữ liệu VF và ảnh ở máy. Chưa coi kiểm thử hoặc quan sát là đã làm khi chưa có kết quả lưu lại.

## 7. Thay đổi sau khóa (ghi giờ và lý do)

Chưa có thay đổi sau bản kế hoạch ban đầu. Thời điểm commit/push phải lấy từ Git thực tế và GitHub, không ghi lùi hoặc coi ngày làm bù là giờ của buổi lab.

- thay đổi 2026-12-11 16:13 GMT+7: bổ sung bằng chứng do P4 cung cấp sau khi soạn kế hoạch: đã xóa xe ego ở lo1/s01f29, pp_id=960 (p18 trong JSON gốc). Ghi 1 lượt đã xác nhận vào audit_log.csv, thuộc phần vòng 2 của lo1; tổng ngân sách dự kiến vẫn là 40. Chưa biết giờ mở cụ thể và chưa xác nhận có lượt khác ngoài nhật ký hay không. Giữ nguyên ngưỡng kiểm định ban đầu.
