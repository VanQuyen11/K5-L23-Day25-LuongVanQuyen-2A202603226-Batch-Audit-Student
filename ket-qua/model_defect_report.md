# Báo cáo lỗi và giới hạn model

Nhóm dùng model để chọn ứng viên kiểm tra và đối chiếu hình học. Không thay toàn bộ nhãn bằng dự đoán, vì đã có trường hợp cả nhãn lẫn model cùng phủ cây/cột, và trường hợp xe bị che không được model ghép đúng.

Ba nhóm vấn đề đã theo dõi:

1. [TK-1](tickets/TK-1.md): box sai vật thể hoặc ego ngoài phạm vi. Đã loại 106 box qua các lượt có bản sao; đây là tổng thao tác dọn nhãn, không phải số lỗi còn lại.
2. [TK-2](tickets/TK-2.md): Car lo4 nhỏ có hệ thống; đã scale 1/0,85, giữ đáy và kiểm tra lại. Không khẳng định lỗi này do model sinh khi chưa biết chuỗi tạo nhãn gốc.
3. [TK-3](tickets/TK-3.md): lo6 lệch cao độ; đã hạ z 0,45 m và kiểm tra lại. Cần phân biệt lỗi nhãn với sai ước lượng mặt đất của script.

Một trường hợp bổ sung là SUV BMW lo2/s04f12 bị gán Truck, đã sửa thành Car. Trường hợp minibus lo2/s05f28 dài 6,35 m còn vướng bảng kích thước: model đề xuất khoảng 11,2 m sẽ bao xe khác, nên không nhận đề xuất đó.

Bản cuối 986 box khớp CVAT task 86. Mẫu theo dõi có 25 trường hợp chưa chốt và một trường hợp quy ước, vì vậy giữ Hold. Không ghi đã hoàn tất kiểm định model hay đạt accuracy nào khi chưa có nhãn chuẩn. Xem [đối chiếu model](qc_model_report.md), [nhật ký bổ sung](corrections_supplement.md) và [quyết định](decision.md).
