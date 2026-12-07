"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """List MỚI các sự kiện theo thứ tự mới nhất trước (events xếp từ cũ tới mới); không sửa events."""
    result = []
    for event in events:
        result.insert(0, event)
    return result


def latest_first_v2(events):
    """Cùng kết quả với latest_first_v1, cài theo giải pháp thứ hai."""
    result = []
    for i in range(len(events) - 1, -1, -1):
        result.append(events[i])
    return result


def recent_message(events, k):
    """Dòng hiển thị k sự kiện mới nhất, dùng giải pháp đã chọn."""
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."
    if not events:
        return "Chưa có hoạt động nào."

    latest = latest_first_v2(events)
    shown = latest[:k]
    return f"{len(shown)} hoạt động gần nhất: {', '.join(shown)}"


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])
