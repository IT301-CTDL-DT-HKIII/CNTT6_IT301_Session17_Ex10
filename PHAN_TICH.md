# Phân tích và thiết kế: bảng thi đua tài xế

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| valid_drivers | List tuple (mã str, tên str, chuyến int, điểm số) | Tuple gồm list bản ghi hợp lệ và list thông báo bỏ qua, giữ thứ tự đầu vào | Điểm ngoài 0–5 bị báo trước; nếu điểm hợp lệ nhưng chuyến âm thì báo số chuyến |
| rank_drivers | List bản ghi tài xế, quy tắc str | List mã theo thứ tự thi đua hoặc danh bạ | Quy tắc bỏ khoảng trắng và không phân biệt hoa thường; sai trả chuỗi Quy tắc không hợp lệ: ... |
| board | List bản ghi, quy tắc str, k int | Tối đa k dòng xếp hạng, sau đó là các dòng bản ghi bị bỏ | Quy tắc sai trả list chỉ có một dòng lỗi; k <= 0 không có dòng xếp hạng nhưng vẫn có dòng bị bỏ; k lớn thì lấy hết |

## 2. Khóa cho quy tắc thi đua

Khóa là (-điểm, -số_chuyến, mã). Điểm và số chuyến là số nên đổi chiều giảm dần bằng dấu âm. Mã để nguyên nên tăng dần. Một lần sorted xử lý đủ cả ba tiêu chí mà không đảo chiều mã.

## 3. Danh bạ bằng hai lượt

Trước hết xếp mã tăng dần. Sau đó xếp tên giảm dần bằng reverse=True. sorted ổn định nên các bản ghi có cùng tên vẫn giữ thứ tự mã tăng từ lượt đầu.

| Lượt | Khóa | Thứ tự sau lượt |
|---|---|---|
| 1 | Mã tăng dần | TX098 Hưng, TX117 Khang, TX150 Minh, TX204 Minh, TX221 Tâm, TX309 Long |
| 2 | Tên giảm dần, ổn định | TX221 Tâm, TX150 Minh, TX204 Minh, TX309 Long, TX117 Khang, TX098 Hưng |

## 4. Giải thuật board và các bước

B1. Chuẩn hóa quy tắc bằng cách bỏ khoảng trắng hai đầu và đổi chữ thường.

B2. Nếu quy tắc không thuộc hai lựa chọn đã cho, trả list có một dòng báo lỗi.

B3. Duyệt bản ghi theo thứ tự ban đầu. Kiểm tra điểm trước; nếu điểm ngoài 0–5 thì ghi thông báo bỏ qua. Nếu điểm hợp lệ, kiểm tra số chuyến âm. Bản ghi đạt cả hai điều kiện được giữ lại.

B4. Xếp tài xế hợp lệ theo quy tắc tương ứng, lấy list mã theo thứ tự.

B5. Lấy tối đa k mã đầu, tạo dòng đánh số cùng tên, điểm và số chuyến. Khi k <= 0 thì không thêm dòng xếp hạng.

B6. Nối các thông báo bản ghi bị bỏ theo thứ tự đầu vào rồi trả list dòng.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Thi đua: TX204 (4.8, 52), TX117 (4.9, 61), TX150 (4.8, 52), TX098 (4.9, 61) | TX098, TX117, TX150, TX204 | TX098, TX117, TX150, TX204 |
| Danh bạ: TX204 Minh, TX150 Minh, TX309 Long, TX221 Tâm | TX221, TX150, TX204, TX309 | TX221, TX150, TX204, TX309 |
| Có TX999 điểm 5.5 và TX888 chuyến -2 | Bỏ qua TX999: điểm 5.5; Bỏ qua TX888: số chuyến -2 | Bỏ qua TX999: điểm 5.5; Bỏ qua TX888: số chuyến -2 |
| Quy tắc  THI ĐUA , k = 2 | Hai dòng đầu TX098 và TX117 | Hai dòng đầu TX098 và TX117 |
| Quy tắc doanh thu | Quy tắc không hợp lệ: doanh thu | Quy tắc không hợp lệ: doanh thu |
| k = 0 và k = 99 | 0 dòng xếp hạng; tối đa 99 dòng lấy hết dữ liệu | 0 dòng xếp hạng; lấy hết dữ liệu |

## 6. Độ phức tạp

Với n tài xế, rank_drivers mất O(n log n) thời gian do sorted; danh bạ thực hiện hai lượt sort vẫn là O(n log n). Bộ nhớ phụ là O(n) vì tạo các list đã xếp.

board mất O(n log n) thời gian: lọc O(n), xếp O(n log n), lập bảng tra mã O(n), rồi tạo tối đa k dòng. Bộ nhớ phụ là O(n) cho danh sách hợp lệ, danh sách mã xếp, bảng tra mã và kết quả. Không hàm nào sửa list tài xế ban đầu.
