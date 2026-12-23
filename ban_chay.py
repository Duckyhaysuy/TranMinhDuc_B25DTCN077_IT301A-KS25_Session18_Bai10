import random

def normalize_code(code):
    return code.strip().upper()


def parse_quantity(quantity):
    text = quantity.strip()
    if not text.isdecimal():
        return None
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value > 0 else None


def check_line(line_number, code, quantity):
    clean_code = normalize_code(code)
    if not clean_code:
        return None, None, f"Bỏ qua dòng {line_number}: mã máy trống"

    value = parse_quantity(quantity)
    if value is None:
        message = f"Bỏ qua dòng {line_number}: số lượng '{quantity}' không hợp lệ"
        return None, None, message

    return clean_code, value, None



def make_sales(n, models=50, seed=1):
    """Tạo n dòng bán ngẫu nhiên của `models` mẫu máy, có lẫn dòng hỏng."""
    rng = random.Random(seed)
    sales = []
    for _ in range(n):
        code = f"M{rng.randrange(models):03d}"
        quantity = str(rng.randint(1, 5))
        dice = rng.random()
        if dice < 0.02:
            code = "  "
        elif dice < 0.05:
            quantity = rng.choice(["0", "-1", "x", "2.5"])
        elif dice < 0.10:
            code = f" {code.lower()} "
        sales.append((code, quantity))
    return sales


def slow_report(sales):
    units = []  
    models = []  
    errors = []
    for line_number, (code, quantity) in enumerate(sales, start=1):
        clean_code, value, error = check_line(line_number, code, quantity)
        if error:
            errors.append(error)
            continue
        if clean_code not in models:
            models.append(clean_code)
        for _ in range(value):
            units.append(clean_code)

    report = []
    for code in models:
        report.append((code, units.count(code)))
    report.sort(key=lambda item: (-item[1], item[0]))
    return report, errors


def add_sale(sales, code, quantity):
    sales.append((code, quantity))
    return len(sales)


def comes_before(left, right):
    if left[1] != right[1]:
        return left[1] > right[1]  
    return left[0] < right[0]     


def merge_sort(items):
    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left = merge_sort(items[:middle])
    right = merge_sort(items[middle:])

    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_before(right[j], left[i]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def sales_report(sales):
    totals = {} 
    errors = []
    for line_number, (code, quantity) in enumerate(sales, start=1):
        clean_code, value, error = check_line(line_number, code, quantity)
        if error:
            errors.append(error)
            continue
        totals[clean_code] = totals.get(clean_code, 0) + value

    return merge_sort(list(totals.items())), errors
