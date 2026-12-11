
"""Nghiệp vụ màn hình bếp của nhà hàng Jollibee: chỉ hiện N đơn gần nhất.

Màn hình giữ đơn trong deque(maxlen=SCREEN_SIZE): thêm đơn mới khi đã đủ thì đơn cũ nhất tự rời màn hình.
Đơn là tuple (mã, món). Hàm đo so sánh ba cách giữ N phần tử gần nhất.
"""

import timeit
from collections import deque

SCREEN_SIZE = 6


class Board:
    """Màn hình bếp: orders là deque(maxlen=SCREEN_SIZE), issued là số đơn đã cấp mã."""

    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def add_order(board, text):
    """Thêm đơn mới và trả về đơn mới cùng đơn bị đẩy khỏi màn hình."""

    # Chuẩn hóa tên món và kiểm tra dữ liệu.
    text = text.strip()

    if not 1 <= len(text) <= 40:
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    # Lưu đơn cũ nhất nếu màn hình đã đầy.
    removed_order = board.orders[0] if len(board.orders) == SCREEN_SIZE else None

    # Cấp mã đơn mới.
    board.issued += 1
    code = f"JB{board.issued:03d}"

    # Thêm đơn vào deque. Nếu đầy, deque tự loại đơn cũ nhất.
    new_order = (code, text)
    board.orders.append(new_order)

    return new_order, removed_order


def make_board():
    """Màn hình mẫu 5 đơn."""
    board = Board()
    for item in ["Gà giòn 2 miếng", "Mì Ý sốt bò", "Burger tôm", "Gà giòn 1 miếng", "Kem sundae"]:
        add_order(board, item)
    return board


def finish(board, text):
    """Bỏ khỏi màn hình đơn có mã được nhập."""

    # Chuẩn hóa mã: bỏ khoảng trắng và chuyển thành chữ hoa.
    code = text.strip().upper()

    # Tìm đơn cần hoàn thành.
    for order in board.orders:
        if order[0] == code:
            board.orders.remove(order)
            return order

    raise ValueError(f"Đơn {code} không có trên màn hình")


def keep_last_del(n, m):
    """Giữ n phần tử gần nhất trong list: thêm m số, đủ n thì del items[0]."""
    items = []
    for k in range(m):
        if len(items) == n:
            del items[0]
        items.append(k)
    return items


def keep_last_slice(n, m):
    """Giữ n phần tử gần nhất trong list: thêm m số, mỗi lần cắt lấy n phần tử cuối."""
    items = []
    for k in range(m):
        items.append(k)
        items = items[-n:]
    return items


def keep_last_deque(n, m):
    """Giữ n phần tử gần nhất bằng deque(maxlen=n)."""

    items = deque(maxlen=n)

    for k in range(m):
        items.append(k)

    return items


def bench_window(sizes, m=20000):
    """Đo thời gian chạy ba cách giữ N phần tử gần nhất, đơn vị mili giây."""

    results = []

    for n in sizes:
        # Đo thời gian chạy từng cách với cùng n và m.
        del_time = timeit.timeit(
            lambda: keep_last_del(n, m),
            number=1
        ) * 1000

        slice_time = timeit.timeit(
            lambda: keep_last_slice(n, m),
            number=1
        ) * 1000

        deque_time = timeit.timeit(
            lambda: keep_last_deque(n, m),
            number=1
        ) * 1000

        results.append((n, del_time, slice_time, deque_time))

    return results
