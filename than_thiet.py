"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Duyệt từng đơn, đếm số đơn của khách đó, thêm vào kết quả nếu đủ điều kiện.
    # Độ phức tạp: O(n^2), bộ nhớ phụ O(n).
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)
    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    ordered = sorted(b.strip().upper() for b in buyers)
    result = []
    i = 0

    while i < len(ordered):
        j = i + 1
        while j < len(ordered) and ordered[j] == ordered[i]:
            j += 1
        if j - i >= min_orders:
            result.append(ordered[i])
        i = j

    return result


if __name__ == "__main__":
    tests = [
        (["KH01", "KH01"], 2),
        (["kh01", " KH01", "KH01 "], 2),
        (["KH09", "KH02"], 1),
        (["KH09", "KH09", "KH02", "KH02"], 1),
        (["KH01", "KH02"], 2),
        ([], 2)
    ]

    for i, (buyers, min_orders) in enumerate(tests, 1):
        print(f"\nBộ {i}")
        print("Dữ liệu:", buyers)
        print("Ngưỡng:", min_orders)
        print("Hàm 1:", loyal_customers(buyers, min_orders))
        print("Hàm 2:", loyal_customers_fast(buyers, min_orders))

    import time

    buyers = [f"KH{i:05d}" for i in range(25000)] * 2
    min_orders = 2

    # Đo mã AI ban đầu
    start = time.perf_counter()
    result = []
    for b in buyers:
        if buyers.count(b) > min_orders and b not in result:
            result.append(b)
    print("Mã AI ban đầu:", time.perf_counter() - start, "giây")

    # Đo hàm 1
    start = time.perf_counter()
    loyal_customers(buyers, min_orders)
    print("Hàm 1:", time.perf_counter() - start, "giây")

    # Đo hàm 2
    start = time.perf_counter()
    loyal_customers_fast(buyers, min_orders)
    print("Hàm 2:", time.perf_counter() - start, "giây")