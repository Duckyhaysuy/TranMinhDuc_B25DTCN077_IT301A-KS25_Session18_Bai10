import time
from collections import Counter
from ban_chay import check_line, make_sales, sales_report


def counter_report(sales):
    totals = Counter()
    errors = []
    for line_number, (code, quantity) in enumerate(sales, start=1):
        clean_code, value, error = check_line(line_number, code, quantity)
        if error:
            errors.append(error)
        else:
            totals[clean_code] += value
    report = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    return report, errors


def best_ms(function, sales, repeat=5):
    best = float("inf")
    for _ in range(repeat):
        start = time.perf_counter()
        function(sales)
        best = min(best, time.perf_counter() - start)
    return best * 1000


def main():
    demo = Counter()
    for code in ("C", "A", "B"):
        demo[code] += 3
    print("most_common():", demo.most_common())

    for seed in range(300):
        sales = make_sales(200, 20, seed)
        assert counter_report(sales) == sales_report(sales)
    print("Cùng kết quả trên 300 bộ: ĐẠT")

    print("n | sales_report (ms) | Counter (ms)")
    for n in (500, 2000, 200_000):
        sales = make_sales(n, 200)
        print(f"{n} | {best_ms(sales_report, sales):.1f} | "
              f"{best_ms(counter_report, sales):.1f}")


if __name__ == "__main__":
    main()
