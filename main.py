
"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank.
Chạy: python main.py
"""

from lenh_cho import (
    make_line,
    money,
    submit,
    pending_total,
    process,
    bench_drain,
    memory_per_item,
)

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""

    # Khởi tạo danh sách mẫu một lần duy nhất
    line = make_line()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem lệnh chờ
        if choice == "1":
            current = line.head

            while current is not None:
                code, account, amount = current.value
                print(f"{code} | {account} | {money(amount)}")
                current = current.next

            print(
                f"Tổng: {line.size} lệnh, {money(pending_total(line))}"
            )

        # Chức năng 2: Nhập lệnh mới
        elif choice == "2":
            account_text = input("Tài khoản nhận: ")
            amount_text = input("Số tiền: ")

            try:
                order = submit(line, account_text, amount_text)
                code, account, amount = order

                print(
                    f"Đã nhập {code}: {money(amount)}. "
                    f"Còn {line.size} lệnh chờ."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Xử lý k lệnh
        elif choice == "3":
            k_text = input("Số lệnh cần xử lý: ")

            try:
                processed = process(line, k_text)

                for code, account, amount in processed:
                    print(f"Đã xử lý {code}: {money(amount)}")

                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Đo thời gian và bộ nhớ
        elif choice == "4":
            print("n | pop(0) (ms) | remove_first (ms)")

            rows = bench_drain(SIZES)

            for n, list_ms, linked_ms in rows:
                print(
                    f"{n} | {list_ms:.1f} | {linked_ms:.1f}"
                )

            slot, node = memory_per_item()

            print(
                f"Bộ nhớ mỗi phần tử: list {slot:.0f} byte, "
                f"node {node} byte"
            )

        # Chức năng 5: Thoát chương trình
        elif choice == "5":
            print("Agribank cảm ơn quý khách!")
            break

        # Lựa chọn không hợp lệ
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
