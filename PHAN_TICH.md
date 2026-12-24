1. Input và Output của từng chức năng

Chức năng 1 Xem thứ tự lên máy bay:
- Input: list passengers.
- Output thường: chép sâu list, xếp bằng Insertion sort theo nhóm, hàng giảm dần, chữ ghế tăng dần rồi in từng dòng. Nếu trống thì in Không còn khách chờ.
- Bẫy 1 ba khóa xếp: nhóm ưu tiên trước, trong cùng nhóm hàng lớn lên trước, cùng hàng chữ ghế nhỏ lên trước nên 31A đứng trước 31F.
- Bẫy 5 không sửa bản gốc: danh sách check-in ban đầu giữ nguyên khi chỉ xem thứ tự; không dùng sort hay sorted.

Chức năng 2 Check-in:
- Input: mã vé, nhóm, ghế dạng chuỗi.
- Output thường: chuẩn hóa mã vé in hoa, nhóm đúng tên chuẩn, ghế viết hoa bỏ số 0 thừa ở hàng, thêm vào cuối passengers và báo Đã check-in <mã>.
- Bẫy 2 viết khác kiểu: vj1007, thường, 25d đổi thành VJ1007, Thường, 25D.
- Bẫy 3 trùng: mã vé đã check-in báo Lỗi: Hành khách đã check-in: <mã>; ghế đã có người kể cả viết thường báo Lỗi: Ghế <ghế> đã có người.
- Dữ liệu sai: sai mã vé báo Lỗi: Mã vé phải có dạng VJ và 4 chữ số; sai nhóm báo Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; sai ghế báo Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F.

Chức năng 3 Mời k khách đầu danh sách:
- Input: passengers và số lượng k.
- Output thường: lấy k khách đầu theo thứ tự ưu tiên, xóa khỏi passengers và in Mời lên máy bay: <mã>, <mã>.
- Bẫy 4 mời quá số khách: k bằng 0, lớn hơn số khách chờ, âm, thập phân, chữ hoặc rỗng báo Lỗi: Số khách phải từ 1 đến <n>; hết khách báo Lỗi: Không còn khách chờ.

Chức năng 4 Thoát:
- In thông báo thoát và dừng chương trình.

Nhập menu sai:
- Báo lỗi chọn từ 1 đến 4 và in lại menu, không dừng chương trình.

2. Luồng chương trình

- Khởi tạo passengers bằng make_passengers.
- Lặp vô hạn: in menu, đọc lựa chọn.
- Chọn 1: gọi sort_passengers rồi in danh sách hoặc Không còn khách chờ.
- Chọn 2: đọc mã vé, nhóm, ghế; gọi check_in rồi in kết quả hoặc lỗi.
- Chọn 3: đọc k; gọi board_passengers rồi in kết quả hoặc lỗi.
- Chọn 4: thoát.
- Chọn sai: báo lỗi rồi quay lại menu.

3. Thiết kế khóa so sánh 3 tiêu chí

- Nhóm đổi thành số tăng dần: Hỗ trợ đặc biệt là 0, SkyBoss là 1, Thường là 2.
- Hàng ghế cần giảm dần nên đổi dấu thành -row. Ví dụ hàng 31 thành -31, hàng 12 thành -12; vì -31 nhỏ hơn -12 nên khách hàng 31 tự động đứng trước khách hàng 12 khi so sánh tăng dần.
- Chữ ghế giữ nguyên chữ in hoa từ A đến F để so tăng dần.
- Kết quả khóa so sánh gồm 3 giá trị: thứ tự nhóm, -row, chữ ghế.

4. Giải thuật Insertion sort từng bước, lưu đồ và chạy tay

B1: Chép sâu từng khách [mã vé, nhóm, ghế] sang list copied.
B2: Cho i chạy từ 1 đến độ dài copied - 1.
B3: Lưu current = copied[i], tính current_key = khóa của current, đặt j = i - 1.
B4: Khi j >= 0 và khóa của copied[j] lớn hơn current_key thì dịch copied[j] sang copied[j + 1] và giảm j đi 1.
B5: Đặt current vào copied[j + 1].
B6: Hết vòng i thì trả về copied.

Lưu đồ:
Bắt đầu -> Chép sâu passengers sang copied -> i = 1 -> i < n?
  Nếu sai -> Trả về copied -> Kết thúc
  Nếu đúng -> current = copied[i], j = i - 1 -> j >= 0 và khóa j > khóa current?
    Nếu đúng -> copied[j + 1] = copied[j] -> j = j - 1 -> Quay lại kiểm tra while
    Nếu sai -> copied[j + 1] = current -> i = i + 1 -> Quay lại kiểm tra i < n

Chạy tay trên 6 khách mẫu:
Ban đầu: [VJ1001, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006]
Sau lượt i = 1 chèn VJ1002 vào ô 0: [VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006]
Sau lượt i = 2 chèn VJ1003 vào ô 1: [VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006]
Sau lượt i = 3 chèn VJ1004 vào ô 0: [VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006]
Sau lượt i = 4 chèn VJ1005 vào ô 2: [VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006]
Sau lượt i = 5 chèn VJ1006 vào ô 2: [VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]
