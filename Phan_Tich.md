Phân tích và thiết kế: thông báo Tiki

1. Input / Output
Chức năng 1: Xem thông báo mới nhất
- Dữ liệu nhập (kiểu): Số thông báo k (int)
- Kết quả in ra khi hợp lệ: k thông báo mới nhất
- Thông báo trong các bẫy: k không hợp lệ, bảng trống; k lớn hơn size thì in tất cả

Chức năng 2: Thêm thông báo
- Dữ liệu nhập (kiểu): Nội dung (str)
- Kết quả in ra khi hợp lệ: Thêm thành công và in số thông báo hiện tại
- Thông báo trong các bẫy: Nội dung trống hoặc dài quá 60 ký tự

Chức năng 3: Xem thông báo theo thứ tự
- Dữ liệu nhập (kiểu): Thứ tự i (int)
- Kết quả in ra khi hợp lệ: Nội dung thông báo thứ i
- Thông báo trong các bẫy: Thứ tự không thuộc khoảng 1 đến size

Chức năng 4: Đo so sánh với list
- Dữ liệu nhập (kiểu): Lựa chọn phép đo (str)
- Kết quả in ra khi hợp lệ: Bảng thời gian thực hiện của hai cấu trúc
- Thông báo trong các bẫy: Lựa chọn không hợp lệ

Chức năng 5: Thoát
- Dữ liệu nhập (kiểu): Lựa chọn 5 (str)
- Kết quả in ra khi hợp lệ: Kết thúc chương trình
- Thông báo trong các bẫy: Báo lỗi nếu chọn sai menu

2. Luồng chương trình
- Khởi tạo bảng gồm 5 thông báo
- Hiển thị menu và nhận lựa chọn
- Kiểm tra dữ liệu nhập
- Gọi hàm xử lý tương ứng
- Hiển thị kết quả hoặc thông báo lỗi
- Lặp lại menu đến khi chọn thoát

3. Big-O
- Thao tác : Thêm vào đầu	
list : O(n)
Danh sách liên kết : O(1)
Lý do : List phải dịch phần tử, danh sách liên kết chỉ cần cập nhật head

- Thao tác : Đọc vị trí i	
list : O(1)
Danh sách liên kết : O(i), trường hợp xấu nhất O(n)
Lý do : List truy cập trực tiếp, danh sách liên kết phải duyệt từng node

4. Số đo trên máy bạn
- Phiên bản Python, máy đo : Python 3.13.14, Windows 11

- Phép đo :	Thêm vào đầu
- n	: 10.000 / 20.000 / 40.000
- list (ms)	: 14.8049 / 42.3833 / 163.2469
- Danh sách liên kết (ms) : 2.3399 / 2.7556 / 6.0622
- Danh sách liên kết tăng: 1,18 lần / 2,20 lần.
- Nhận xét: Gần đúng với O(n^2) và O(n) khi thêm n phần tử

- Phép đo: Đọc 200 vị trí
- n: 2.000 / 4.000 / 8.000
- list (ms): 0.0132 / 0.0102 / 0.0098
- Danh sách liên kết (ms): 6.9187 / 9.4628 / 10.3654
- List thay đổi: 0,77 lần / 0,96 lần.
- Danh sách liên kết tăng: 1,37 lần / 1,10 lần.
- Nhận xét: List gần như không đổi, danh sách liên kết tăng theo n nhưng chưa sát tỷ lệ lý thuyết

5. Kết luận
- Danh sách liên kết phù hợp với bảng thông báo thường xuyên thêm mới ở đầu
- List phù hợp với màn hình truy cập thông báo theo vị trí