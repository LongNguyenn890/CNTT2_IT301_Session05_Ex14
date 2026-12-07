# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` |list | list mới xếp mới nhất trước| Rỗng -> [] <br> 1 phần tử -> [x] <br> Sự kiện trùng tên giữ đúng thứ tự|
| `latest_first_v2(events)` | list| list mới xếp mới nhất trước| Rỗng -> [] <br> 1 phần tử -> [x] <br> Sự kiện trùng tên giữ đúng thứ tự|
| `recent_message(events, k)` | list, int| str: "{m} hoạt động gần nhất: ..."| k <= 0 -> "Số sự kiện cần hiện phải lớn hơn 0." <br> Rỗng:"Chưa có hoạt động nào." <br> k > len(events) -> Hiện tất cả |

## 2. Giải pháp 1

Ý tưởng:Tạo list rỗng result, duyệt từng sự kiện trong events từ cũ tới mới và dùng result.insert(0, event) để đưa sự kiện mới hơn lên đầu. Mỗi lần chèn ở vị trí 0, Python phải dịch toàn bộ các phần tử hiện có sang phải 1 ô.

Minh họa trên ví dụ ở mục 1: [] -> ['Đặt GrabBike'] -> ['Thanh toán 25.000đ', 'Đặt GrabBike']-> ... -> ['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']

Mã giả:
```
Hàm latest_first_v1(events):
    result ← []
    Với mỗi event trong events:
        Chèn event vào vị trí 0 của result
    Trả về result
```
## 3. Giải pháp 2

Ý tưởng:Tạo list rỗng result, duyệt chỉ số i ngược từ len(events) - 1 về 0 và thêm events[i] vào cuối result bằng append(). Nhờ thêm ở cuối list, không có phần tử nào bị dịch chuyển.

Minh họa trên ví dụ ở mục 1: [] -> ['Nhận ưu đãi'] -> ['Nhận ưu đãi', 'Đặt GrabFood'] -> ... -> ['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']

Mã giả:
```
Hàm latest_first_v2(events):
    result ← []
    Với i từ len(events) - 1 lùi về 0:
        Thêm events[i] vào cuối result
    Trả về result
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 25.000|  0.0917| 0.000957| 312.487.500| 0 dịch (25.000 append)|
| 50.000|  0.2788| 0.001783| 1.249.975.000| 0 dịch (50.000 append)|
| 100.000| 1.5248| 0.009411| 4.999.950.000| 0 dịch (100.000 append)|

Phiên bản Python và máy đo:

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n^2)| O(n)|
| Bộ nhớ phụ (Big-O) | O(n)| O(n)|
| Kết quả đo | Tăng gấp 4 lần khi n gấp đôi| Tăng tuyến tính|
| Dễ đọc, dễ bảo trì | Ngắn, dễ hiểu| Ngắn gọn, rõ ràng, dễ hiểu|
| Phù hợp với bối cảnh | Không phù hợp (màn hình mở rất chậm với 200.000 sự kiện)| Rất phù hợp (mở tức thì, dưới 1 giây)|

Giải pháp được chọn và lý do:Chọn Giải pháp 2 (latest_first_v2) cho recent_message vì độ phức tạp O(n) nhanh hơn hàng trăm lần so với O(n^2), không phải dịch chuyển tham chiếu nên đáp ứng dư giả yêu cầu mở màn hình dưới 1 giây với 200.000 sự kiện.

