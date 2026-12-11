
"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""

from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""

    board = make_board()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem màn hình bếp.
        if choice == "1":
            for code, item in board.orders:
                print(f"{code} | {item}")

            print(f"Đang hiện {len(board.orders)}/6 đơn")

        # Chức năng 2: Thêm đơn mới.
        elif choice == "2":
            text = input("Món: ")

            try:
                new_order, removed_order = add_order(board, text)
                code, item = new_order

                print(f"Đã thêm {code}: {item}.")

                if removed_order is not None:
                    print(f"{removed_order[0]} rời màn hình.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Hoàn thành đơn.
        elif choice == "3":
            code = input("Mã đơn: ")

            try:
                completed_order = finish(board, code)
                print(
                    f"Đã xong {completed_order[0]}: "
                    f"{completed_order[1]}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Đo ba cách giữ N phần tử gần nhất.
        elif choice == "4":
            results = bench_window(SIZES)

            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")

            for n, del_time, slice_time, deque_time in results:
                print(
                    f"{n} | {del_time:.1f} | "
                    f"{slice_time:.1f} | {deque_time:.1f}"
                )

        # Chức năng 5: Thoát chương trình.
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break

        # Nhập menu không phải số.
        elif not choice.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        # Nhập số ngoài phạm vi.
        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
