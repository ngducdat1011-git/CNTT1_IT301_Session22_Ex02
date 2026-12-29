# Phân tích và thiết kế: lịch khám Tâm Anh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch khám | Không có | Các dòng <vị trí>. <bác sĩ> \| <giờ> \| <bệnh nhân> từ 0 | Lịch rỗng: không in dòng nào; không làm hỏng visits |
| 2. Tra lượt khám | doctor_raw: str (chuẩn hóa BS###) | Các dòng giữ chỉ số gốc + <BS>: <k> lượt khám, từ vị trí <i> đến <j> | Sai mã -> Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số; chưa có -> <BS>: chưa có lượt khám (vị trí chèn <i>); 2 đầu/nhiều lượt/rỗng -> đúng biên |
| 3. Thêm lượt khám | doctor_raw, time_raw, patient_raw (str) | Đã thêm <BS> lúc <HH:MM> ở vị trí <i> | Sai mã BS/BN, sai giờ, trùng giờ -> Lỗi: ... và không sửa visits; chèn đầu/giữa/cuối nhóm đúng giờ |
| 4. Thoát | Lựa chọn "4" | Lịch có <n> lượt khám. Tạm biệt! | Chọn sai menu (vd "9") -> Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và lặp tiếp |

## 2. Luồng chương trình

1. Khởi tạo visits = make_visits(), gọi show_menu().
2. Vòng lặp đọc choice = input("Chọn chức năng (1-4): ").strip().
3. Nếu "1": show_rows(visits, 0).
4. Nếu "2": chuẩn hóa mã bằng check_doctor, gọi visits_of(visits, doctor); nếu có kết quả thì show_rows(rows, start) và in tổng số/khoảng [start, start + len(rows) - 1], ngược lại in vị trí chèn start.
5. Nếu "3": kiểm tra check_doctor, check_time, gọi add_visit(...); nếu hợp lệ in Đã thêm ... ở vị trí ..., nếu ValueError in Lỗi: <msg> và giữ nguyên visits.
6. Nếu "4": in Lịch có <n> lượt khám. Tạm biệt! rồi break.
7. Khác: in thông báo lựa chọn không hợp lệ; cuối mỗi vòng (trừ thoát) gọi show_menu().

## 3. first_position và after_last: giải thuật, chạy tay

### Giải thuật
Cả hai dùng tìm kiếm nhị phân nửa mở [low, hight) với low = 0, hight = len(visits):
- first_position(visits, doctor): điều kiện dịch hight = mid là visits[mid][0] >= doctor (tìm lower_bound).
- after_last(visits, doctor): điều kiện dịch hight = mid là visits[mid][0] > doctor (tìm upper_bound).

Điểm khác nhau duy nhất: >= (trong first_position) so với > (trong after_last).

### Chạy tay trên make_visits() (độ dài 8, mã bác sĩ tại các chỉ số: 0:BS101, 1:BS101, 2:BS104, 3:BS104, 4:BS104, 5:BS108, 6:BS112, 7:BS112)
- BS104
  - first_position: (0,8) mid=4 BS104>=BS104 -> hight=4; (0,4) mid=2 BS104>=BS104 -> hight=2; (0,2) mid=1 BS101<BS104 -> low=2 => trả 2.
  - after_last: (0,8) mid=4 BS104<=BS104 -> low=5; (5,8) mid=6 BS112>BS104 -> hight=6; (5,6) mid=5 BS108>BS104 -> hight=5 => trả 5.
  - Số lượt: 5 - 2 = 3 (vị trí 2 đến 4).
- BS105
  - first_position: mid=4 (BS104)->low=5; mid=6 (BS112)->hight=6; mid=5 (BS108)->hight=5 => trả 5.
  - after_last: mid=4->low=5; mid=6->hight=6; mid=5->hight=5 => trả 5.
  - Số lượt: 5 - 5 = 0 (vị trí chèn 5).

## 4. So với cách "gặp là dừng rồi đi hai phía"

- Vì sao chậm: Nếu bác sĩ có k lượt, việc quét ngược/xuôi tuyến tính tốn thêm O(k) (và khi k lớn hoặc nhiều truy vấn lặp lại sẽ mất lợi thế biên).
- Vì sao dễ sót: Nếu cài đặt sai điều kiện biên khi lùi/tiến hoặc dừng sớm khi gặp bản ghi trùng/khác định dạng, có thể bỏ sót lượt đầu/cuối của nhóm.
- Big-O:
  - Hai lần tìm kiếm nhị phân: O(log n) thời gian, O(1) bộ nhớ phụ (không kể slice kết quả O(k)).
  - Gặp rồi đi hai phía: O(log n + k) (tệ nhất O(n) nếu toàn bộ lịch là một bác sĩ).

## 5. Thêm lượt khám và Big-O

- Sau khi xác định đoạn [start, end) của doctor bằng first_position và after_last, add_visit chạy tìm kiếm nhị phân theo visit_time trên [start, end) để tìm vị trí chèn low và kiểm tra trùng giờ (visits[low][1] == visit_time), sau đó gọi visits.insert(low, ...).
- Tra cứu (visits_of): O(log n) cho 2 lần tìm kiếm nhị phân + O(k) để sao chép k lượt trả về.
- Thêm (add_visit): O(log n) để tìm đoạn và vị trí theo giờ + O(n) để dịch phần tử khi list.insert.