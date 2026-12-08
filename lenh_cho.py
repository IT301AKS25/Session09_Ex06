
"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền).
Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size.
Không dùng list Python để lưu danh sách lệnh.
"""

import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""

        # Tạo node mới
        new_node = Node(value)

        # Nếu danh sách đang rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới sau tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size."""

        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")

        # Lưu giá trị node đầu
        value = self.head.value

        # Di chuyển head sang node tiếp theo
        self.head = self.head.next
        self.size -= 1

        # Nếu vừa lấy node cuối cùng
        if self.head is None:
            self.tail = None

        return value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh chuyển tiền, kiểm tra dữ liệu và cấp mã lệnh."""

    # Chuẩn hóa dữ liệu đầu vào
    account = account_text.strip()
    amount_input = amount_text.strip()

    # Kiểm tra tài khoản gồm đúng 13 chữ số ASCII
    if (
        len(account) != 13
        or not all("0" <= char <= "9" for char in account)
    ):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")

    # Kiểm tra số tiền phải là số nguyên
    if not amount_input or not all("0" <= char <= "9" for char in amount_input):
        raise ValueError(
            "Số tiền phải là số nguyên từ 10.000 đến 500.000.000"
        )

    amount = int(amount_input)

    # Kiểm tra giới hạn số tiền
    if amount < 10000 or amount > 500000000:
        raise ValueError(
            "Số tiền phải là số nguyên từ 10.000 đến 500.000.000"
        )

    # Chỉ cấp mã sau khi dữ liệu hợp lệ
    line.issued += 1
    code = f"LC{line.issued:04d}"

    # Tạo lệnh và thêm vào cuối hàng chờ
    order = (code, account, amount)
    line.add_last(order)

    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [
        ("1500201234567", "2500000"),
        ("3100205551234", "15000000"),
        ("1500209876543", "750000"),
        ("5400201112223", "120000000"),
    ]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""

    total = 0
    current = line.head

    # Duyệt từng node để cộng số tiền
    while current is not None:
        total += current.value[2]
        current = current.next

    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh theo thứ tự nhập."""

    # Kiểm tra k là số nguyên dương
    try:
        k_input = k_text.strip()
        if not k_input or not all("0" <= char <= "9" for char in k_input):
            raise ValueError

        k = int(k_input)
        if k <= 0:
            raise ValueError
    except (ValueError, AttributeError):
        raise ValueError("Số lệnh phải là số nguyên dương")

    # Kiểm tra danh sách có lệnh chờ hay không
    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    # Lấy tối đa k lệnh đầu tiên
    processed = []
    count = min(k, line.size)

    for _ in range(count):
        processed.append(line.remove_first())

    return processed


def bench_drain(sizes, number=1):
    """Đo thời gian lấy hết n phần tử bằng list.pop(0) và remove_first.

    Việc tạo dữ liệu được thực hiện bên ngoài phần tính giờ.
    Trả về list bộ (n, ms list, ms danh sách liên kết).
    """

    results = []

    for n in sizes:
        list_total = 0
        linked_total = 0

        for _ in range(number):
            # Dựng dữ liệu trước khi bắt đầu đo
            python_list = list(range(n))

            # Đo riêng thao tác lấy hết phần tử đầu của list
            list_time = timeit.timeit(
                lambda: drain_list(python_list),
                number=1,
            )
            list_total += list_time

            # Dựng danh sách liên kết trước khi bắt đầu đo
            line = OrderLine()
            for value in range(n):
                line.add_last(value)

            # Đo riêng thao tác remove_first
            linked_time = timeit.timeit(
                lambda: drain_linked(line),
                number=1,
            )
            linked_total += linked_time

        # Đổi giây sang mili giây và lấy trung bình
        list_ms = list_total * 1000 / number
        linked_ms = linked_total * 1000 / number

        results.append((n, list_ms, linked_ms))

    return results


def drain_list(values):
    """Lấy hết phần tử đầu của list."""
    while values:
        values.pop(0)


def drain_linked(line):
    """Lấy hết node đầu của danh sách liên kết."""
    while line.size > 0:
        line.remove_first()


def memory_per_item():
    """Tính số byte cho mỗi phần tử theo công thức đề bài."""

    # Bộ nhớ tăng thêm của một ô list
    slot = (
        sys.getsizeof([0] * 1000) - sys.getsizeof([])
    ) / 1000

    # Bộ nhớ của node và dictionary chứa thuộc tính node
    sample = Node(0)
    node = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)

    return slot, node
