 1. Input / Output

| Chức năng | Input | Output thường |
|---|---|---|
| 1. Xem báo cáo | danh sách dòng bán | `<hạng>. <mã>: <tổng> máy`, sau đó các dòng bỏ qua |
| 2. Thêm dòng | mã, số lượng (chuỗi) | `Đã thêm dòng <k>` |
| 3. Đo | n = 500, 1.000, 2.000; 50 mẫu | bảng thời gian bản cũ và bản mới (ms) |
| 4. Thoát | lựa chọn 4 | `Tạm biệt!` |

Chọn ngoài 1-4: báo lựa chọn không hợp lệ rồi in lại menu.

| Trường hợp | Chức năng 1 | Chức năng 2 | Chức năng 3, 4 |
|---|---|---|---|
| Danh sách rỗng | `Chưa có dòng bán` | thêm thành dòng 1 | không phụ thuộc danh sách |
| Bẫy 1: `ip15-128`, `" b2 "` | gộp thành `IP15-128`, `B2` | lưu nguyên văn, chuẩn hóa khi báo cáo | không đổi |
| Bẫy 2: mã trống, số lượng `0`, `-1`, `x`, `2.5` | bỏ qua, ghi đúng số dòng, theo thứ tự | vẫn thêm và trả về số dòng | không đổi |
| Bẫy 3: cùng số máy | xếp theo mã | không đổi | không đổi |
| Bẫy 4: dữ liệu ngẫu nhiên | giống bản cũ, không sửa danh sách | không đổi | hai bản chỉ đọc dữ liệu |
| Bẫy 5: 200.000 dòng, 200 mẫu | dưới 2 giây | O(1) trung bình | không đổi |

Một dòng vừa trống mã vừa sai số lượng chỉ báo lỗi mã trống (kiểm tra mã trước).

 2. Luồng chương trình

```
sales = dữ liệu ban đầu
lặp:
    in menu, đọc lựa chọn
    1: rỗng -> "Chưa có dòng bán"; ngược lại sales_report(sales), in kết quả
    2: đọc mã, số lượng -> add_sale -> in số dòng
    3: với n trong (500, 1000, 2000): make_sales, đo hai hàm, in
    4: thoát
    khác: báo không hợp lệ
```

```
sales_report(sales):
    totals = {}, errors = []
    với mỗi dòng (đếm từ 1):
        chuẩn hóa mã, kiểm tra số lượng
        sai  -> thêm vào errors
        đúng -> totals[mã] += số lượng
    sắp xếp trộn totals theo (số máy giảm, mã tăng)
    trả về (report, errors)
```

 3. Đọc slow_report

n là số dòng, U là tổng số máy, m là số mẫu.

| Phần | Big-O |
|---|---|
| Duyệt và kiểm tra dòng | O(n) (coi độ dài mỗi chuỗi là nhỏ) |
| `clean_code not in models` | O(n·m) |
| `units.append` từng máy | O(U) |
| `units.count(code)` cho mỗi mẫu | **O(m·U), chậm nhất** |
| Sắp xếp | O(m log m) |

Tổng: **O(n·m + m·U + m log m)**.

Bộ nhớ phụ của `units` là **O(U)**: mỗi máy chiếm một tham chiếu (8 byte trên máy 64 bit, cộng phần cấp phát dư). Đo bằng `sys.getsizeof` (chỉ tính list, không tính chuỗi), 50 mẫu:

| n | U | units (byte) |
|---|---|---|
| 500 | 1.489 | 12.728 |
| 1.000 | 2.919 | 26.040 |
| 2.000 | 5.761 | 47.160 |
| 20.000 | 57.124 | 499.960 |

 4. Thiết kế sales_report

- **Lưu gì:** dict `totals` (mã → tổng số máy) và list `errors`. Không tạo `units`.
- **Thời gian:** O(n) để cộng dồn (dict tra cứu O(1) trung bình) và O(m log m) để sắp xếp. Tổng **O(n + m log m)**.
- **Bộ nhớ phụ:** O(m + số dòng lỗi).
- **Vì sao sắp xếp trộn:** luôn O(m log m), kể cả trường hợp xấu nhất, và dễ viết. Sắp xếp chèn hoặc chọn là O(m²). Sắp xếp nhanh có thể rơi vào O(m²). Đổi lại, sắp xếp trộn tốn thêm O(m) bộ nhớ.

**Vì sao giống bản cũ:**

1. Hai bản dùng chung `check_line`, nên chấp nhận và bỏ qua đúng những dòng như nhau, cùng thứ tự thông báo.
2. `totals[mã]` bằng tổng số lượng các dòng hợp lệ của mã đó, đúng bằng `units.count(mã)`.
3. Mỗi mã chỉ xuất hiện một lần, nên khóa (số máy giảm, mã tăng) chỉ cho đúng một thứ tự.

 5. Số đo chức năng 3

Python 3.13.18, lấy lần nhanh nhất trong 5 lần chạy.

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 500 | 0.8 | 0.2 |
| 1.000 | 1.5 | 0.3 |
| 2.000 | 3.0 | 0.5 |

Khi n gấp đôi, cả hai tăng gần gấp đôi vì m cố định bằng 50. Với n = 20.000, bản cũ mất khoảng 31 ms. Bản cũ chỉ chậm hẳn khi cả số mẫu m và tổng số máy U cùng lớn.

 6. Nghiên cứu mở rộng (AI-1): Counter và most_common

`Counter` là dict dùng để đếm. `most_common()` xếp theo số lượng giảm dần, các phần tử bằng nhau giữ **thứ tự gặp đầu tiên**, không theo mã. Thử thêm `C`, `A`, `B`, mỗi mã 3 máy:

```
most_common(): [('C', 3), ('A', 3), ('B', 3)]
```

Đề cần `A, B, C`, nên không dùng trực tiếp được. `nghien_cuu.py` dùng `Counter` để cộng dồn rồi `sorted` với khóa `(-số máy, mã)`. Kết quả giống `sales_report` trên 300 bộ.