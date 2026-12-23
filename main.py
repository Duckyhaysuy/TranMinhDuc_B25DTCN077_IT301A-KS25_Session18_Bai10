import time
from ban_chay import add_sale, make_sales, sales_report, slow_report
MENU = """===== FPT SHOP - MẪU MÁY BÁN CHẠY =====
1. Xem báo cáo bán chạy
2. Thêm dòng bán
3. Đo bản cũ và bản mới
4. Thoát"""


def initial_sales():
    return [
        ("IP15-128", "1"),
        ("OPPO-A3", "3"),
        ("SS-A55", "3"),
        ("RN13", "x"),
        ("ip15-128", "1"),
        ("", "2"),
        ("RN13", "1"),
        ("SS-A55", "0"),
        ("IP15-128", "1"),
    ]


def show_report(sales):
    if not sales:
        print("Chưa có dòng bán")
        return
    report, errors = sales_report(sales)
    for rank, (code, total) in enumerate(report, start=1):
        print(f"{rank}. {code}: {total} máy")
    for error in errors:
        print(error)


def input_sale(sales):
    code = input("Mã mẫu máy: ")
    quantity = input("Số lượng: ")
    line_number = add_sale(sales, code, quantity)
    print(f"Đã thêm dòng {line_number}")


def measure_ms(function, sales, repeat=5):
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        function(sales)
        best = min(best, time.perf_counter() - start)
    return best * 1000


def benchmark():
    print("n | bản cũ (ms) | bản mới (ms)")
    for n in (500, 1000, 2000):
        data = make_sales(n, 50)
        old_ms = measure_ms(slow_report, data)
        new_ms = measure_ms(sales_report, data)
        print(f"{n} | {old_ms:.1f} | {new_ms:.1f}")


def main():
    sales = initial_sales()
    while True:
        print(MENU)
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                show_report(sales)
            elif choice == "2":
                input_sale(sales)
            elif choice == "3":
                benchmark()
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4")
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập hoặc bấm Ctrl+C: thoát êm
            print("\nTạm biệt!")
            break
        except UnicodeError:
            print("Không đọc được dữ liệu vừa nhập, vui lòng nhập lại")
        print()


if __name__ == "__main__":
    main()
