import ast
import inspect
import os
import random
import subprocess
import sys
import time

import ban_chay
from ban_chay import make_sales, sales_report, slow_report

FOLDER = os.path.dirname(os.path.abspath(__file__))


def check_edge_cases():
    assert sales_report([]) == ([], [])
    assert sales_report([("ip15-128", "1"), ("IP15-128", "2"), (" b2 ", "1")]) == (
        [("IP15-128", 3), ("B2", 1)], [])

    bad = [("", "1"), ("A", "0"), ("A", "-1"), ("A", "x"), ("A", "2.5")]
    expected = ["Bỏ qua dòng 1: mã máy trống"]
    for line_number, (_, quantity) in enumerate(bad[1:], start=2):
        expected.append(
            f"Bỏ qua dòng {line_number}: số lượng '{quantity}' không hợp lệ")
    assert sales_report(bad) == ([], expected)

    tie = [("C", "3"), ("A", "3"), ("B", "3"), ("D", "4")]
    assert sales_report(tie)[0] == [("D", 4), ("A", 3), ("B", 3), ("C", 3)]


def random_sales(rng):
    codes = ["a1", "A1", " a1 ", "b2", "B10", "B2", "", "   ", "c-3"]
    quantities = ["1", "2", "3", "10", "03", " 4 ", "+5", "1_0",
                  "0", "-1", "x", "2.5", "", "²"]
    return [(rng.choice(codes), rng.choice(quantities))
            for _ in range(rng.randint(0, 40))]


def check_same_result():
    rng = random.Random(2026)
    for _ in range(300):
        sales = random_sales(rng)
        original = list(sales)
        assert sales_report(sales) == slow_report(sales), sales
        assert sales == original, "Danh sách dòng bán bị sửa"


def check_big_data():
    banned = {"count", "sort", "sorted", "slow_report"}
    functions = (ban_chay.sales_report, ban_chay.merge_sort,
                 ban_chay.comes_before, ban_chay.check_line,
                 ban_chay.normalize_code, ban_chay.parse_quantity)
    for function in functions:
        tree = ast.parse(inspect.getsource(function))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                name = getattr(node.func, "attr", getattr(node.func, "id", ""))
                assert name not in banned, f"{function.__name__} gọi {name}()"

    sales = make_sales(200_000, 200)
    start = time.perf_counter()
    report, _ = sales_report(sales)
    seconds = time.perf_counter() - start
    assert len(report) == 200
    assert seconds < 2, f"Chạy mất {seconds:.2f} giây"


def check_menu():
    keys = ["1", "2", "rn13", "5", "2", "SS-A55", "2.5", "1",
            "2", "", "abc", "9", "", "abc", "3", "4"]
    result = subprocess.run(
        [sys.executable, os.path.join(FOLDER, "main.py")],
        input="\n".join(keys) + "\n",
        capture_output=True, text=True, encoding="utf-8", timeout=60,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    assert result.returncode == 0, result.stderr
    messages = [
        "1. IP15-128: 3 máy",
        "4. RN13: 1 máy",
        "Bỏ qua dòng 4: số lượng 'x' không hợp lệ",
        "Bỏ qua dòng 6: mã máy trống",
        "Bỏ qua dòng 8: số lượng '0' không hợp lệ",
        "Đã thêm dòng 10",
        "Đã thêm dòng 11",
        "1. RN13: 6 máy",
        "Bỏ qua dòng 11: số lượng '2.5' không hợp lệ",
        "Đã thêm dòng 12",
        "Lựa chọn không hợp lệ",
        "n | bản cũ (ms) | bản mới (ms)",
        "2000 | ",
        "Tạm biệt!",
    ]
    for message in messages:
        assert message in result.stdout, f"Thiếu thông báo: {message}"


def main():
    checks = [
        ("Bẫy dữ liệu", check_edge_cases),
        ("Cùng kết quả với bản cũ (300 bộ)", check_same_result),
        ("Dữ liệu lớn", check_big_data),
        ("Chương trình menu", check_menu),
    ]
    passed = 0
    for number, (name, check) in enumerate(checks, start=1):
        try:
            check()
        except Exception as error:  # báo lỗi rồi chạy tiếp mục sau
            print(f"Mục {number} - {name}: LỖI - {error}")
        else:
            print(f"Mục {number} - {name}: ĐẠT")
            passed += 1
    print(f"Kết quả: {passed}/{len(checks)} mục đạt")
    sys.exit(0 if passed == len(checks) else 1)


if __name__ == "__main__":
    main()
