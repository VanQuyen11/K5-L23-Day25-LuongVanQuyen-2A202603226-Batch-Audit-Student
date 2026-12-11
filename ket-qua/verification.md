# Kiểm chứng bản cuối

Đã đối chiếu độc lập 986 box giữa JSON và CVAT task 86: hình học, lớp, cảnh báo và occlusion khớp. Mỗi lần ghi kiểm tra bản máy chủ chưa thay đổi so với bản sao. Chênh lệch thứ tự thuộc tính không làm thay đổi giá trị.

60 mẫu có định danh và hash đúng bản cuối, không trùng; ít nhất 8 mỗi lô. Có 35 dòng chốt mã hợp lệ: 34 OK, 1 E3; 25 dòng chưa chốt.

Kiểm tra ghép model: 6/6 đạt; hash nguồn và mẫu đều đúng. Chấm lại trên 36 frame với 2.274 dự đoán.

| Lô | Box | SHA-256 tệp cuối |
| --- | ---: | --- |
| lo1 | 193 | `c202446cb66d93559a92187c56f6d785b2c04c1bef029d8502539213c4f94ab1` |
| lo2 | 143 | `cf0a9fe81e788ce18f4306f5bef5705a19f4fb759846738ffe05d9d0fadff295` |
| lo3 | 167 | `1d5633a6a2c89d779d69b2d9c8e84c3edfb286044aa9be9ce6a3babcc60c9bc5` |
| lo4 | 156 | `9bf0b0497f4470d1c2c69db349c5daa083824d133225518e79236771338a2684` |
| lo5 | 155 | `7f300d69526e04d021570e7fbc8c16f9c7c933a64cad5b6d46f345ea21544a12` |
| lo6 | 172 | `b50a9eb58acbf632ca9f9aff167512567cea1877d264f3dd04d22a41f8a07aa5` |

Bản máy đọc và bằng chứng đầy đủ được giữ tại local/final_review/acceptance.json.

Kiểm thử repo: 70/70 pytest đạt (37,84 giây), dùng thư mục tạm riêng trong local/final_review vì thư mục TEMP mặc định bị từ chối truy cập. 23 kiểm thử unittest cũng đạt. PDF có 5 trang, đã xem đủ các trang và không tràn khung.
