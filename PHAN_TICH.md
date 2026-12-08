# Phân tích và thiết kế: Agribank Pending Transfers CLI

## 1. Input / Output

| Chức năng       | Input                                  | Output khi hợp lệ                                                         | Trường hợp lỗi                                                                                  |
| --------------- | -------------------------------------- | ------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| 1. Xem lệnh chờ | Không có                               | In từng lệnh, tổng số lệnh và tổng tiền                                   | Danh sách rỗng: in tổng 0 lệnh, 0đ                                                              |
| 2. Nhập lệnh    | Tài khoản nhận, số tiền                | Tạo mã LCxxxx, thêm lệnh vào cuối hàng chờ                                | Tài khoản không đủ 13 chữ số; số tiền không phải số nguyên hoặc ngoài khoảng 10.000–500.000.000 |
| 3. Xử lý lệnh   | Số nguyên dương k                      | Lấy tối đa k lệnh từ đầu hàng chờ, theo thứ tự nhập                       | k không phải số nguyên dương; danh sách không còn lệnh                                          |
| 4. Đo           | Các giá trị n = 10.000, 20.000, 40.000 | Thời gian lấy hết dữ liệu bằng pop(0), remove_first và bộ nhớ mỗi phần tử | Không có dữ liệu đầu vào cần kiểm tra                                                           |
| 5. Thoát        | Không có                               | In lời cảm ơn và kết thúc chương trình                                    | Không có                                                                                        |

### Các trường hợp kiểm tra dữ liệu

- Tài khoản phải có đúng 13 chữ số. Nếu sai, báo:
  `Số tài khoản phải gồm 13 chữ số`.
- Số tiền phải là số nguyên từ 10.000 đến 500.000.000. Nếu sai, báo:
  `Số tiền phải là số nguyên từ 10.000 đến 500.000.000`.
- Số lệnh cần xử lý phải là số nguyên dương. Nếu sai, báo:
  `Số lệnh phải là số nguyên dương`.
- Nếu không còn lệnh chờ, báo:
  `Không có lệnh chờ xử lý`.
- Nếu nhập chức năng ngoài phạm vi 1–5, báo:
  `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

### Khởi tạo

1. Tạo một đối tượng OrderLine.
2. Thêm 4 lệnh mẫu bằng hàm make_line().
3. Khởi tạo issued = 4 để mã lệnh tiếp theo là LC0005.
4. Hiển thị menu và chờ người dùng chọn chức năng.

### Chức năng 1 – Xem lệnh chờ

1. Gán current = head.
2. Duyệt từng node đến khi current là None.
3. In mã lệnh, tài khoản nhận và số tiền.
4. Gọi pending_total() để tính tổng tiền.
5. In tổng số lệnh và tổng tiền.

### Chức năng 2 – Nhập lệnh

1. Nhập tài khoản nhận và số tiền.
2. Kiểm tra tài khoản có đúng 13 chữ số.
3. Kiểm tra số tiền là số nguyên trong khoảng cho phép.
4. Tăng issued và tạo mã LCxxxx.
5. Tạo tuple (mã lệnh, tài khoản, số tiền).
6. Gọi add_last() để thêm lệnh vào cuối hàng chờ.
7. Thông báo mã lệnh và số lệnh còn chờ.

Nếu dữ liệu sai, báo lỗi và quay lại menu. Không tăng issued khi dữ liệu không hợp lệ.

### Chức năng 3 – Xử lý lệnh

1. Nhập số lệnh k.
2. Kiểm tra k là số nguyên dương.
3. Kiểm tra hàng chờ có lệnh.
4. Lấy tối đa min(k, size) lệnh bằng remove_first().
5. In từng lệnh đã xử lý.
6. In số lệnh còn chờ.

Nếu lấy hết danh sách, head và tail đều phải là None, size bằng 0. Khi nhập lệnh mới, lệnh mới trở thành cả head và tail. Mã lệnh tiếp tục tăng, không dùng lại mã cũ.

### Chức năng 4 – Đo hiệu năng và bộ nhớ

1. Với từng n, tạo sẵn list có n phần tử.
2. Đo riêng vòng lặp pop(0) cho đến khi list rỗng.
3. Tạo sẵn OrderLine có n node.
4. Đo riêng vòng lặp remove_first() cho đến khi danh sách rỗng.
5. Chuyển thời gian từ giây sang mili giây.
6. Dùng sys.getsizeof() để tính bộ nhớ mỗi ô list và mỗi node.

Thời gian tạo dữ liệu không được tính vào thời gian lấy phần tử.

## 3. Phân tích thời gian

| Thao tác              | List Python | Danh sách liên kết đơn | Lý do                                                                                       |
| --------------------- | ----------- | ---------------------- | ------------------------------------------------------------------------------------------- |
| Lấy một phần tử ở đầu | O(n)        | O(1)                   | pop(0) phải dịch chuyển các phần tử còn lại; remove_first chỉ cập nhật head                 |
| Lấy hết n phần tử     | O(n²)       | O(n)                   | pop(0) phải dịch chuyển nhiều lần; remove_first chỉ thực hiện thao tác cố định cho mỗi node |

### Giải thích độ phức tạp

- Với list, pop(0) phải dịch chuyển n - 1 phần tử sau vị trí đầu tiên.
- Lấy hết n phần tử bằng pop(0) có tổng chi phí tỷ lệ với n + (n - 1) + ... + 1, tức O(n²).
- Với danh sách liên kết, remove_first chỉ lấy giá trị ở head, cập nhật head và size. Mỗi lần là O(1).
- Lấy hết n node cần thực hiện n lần remove_first, nên tổng thời gian là O(n).

### Số đo thực tế

Phiên bản Python: [Điền phiên bản Python trên máy]

Máy đo: [Điền CPU và RAM nếu cần]

|      n |     pop(0) (ms) | remove_first (ms) |
| -----: | --------------: | ----------------: |
| 10.000 | [Số đo thực tế] |   [Số đo thực tế] |
| 20.000 | [Số đo thực tế] |   [Số đo thực tế] |
| 40.000 | [Số đo thực tế] |   [Số đo thực tế] |

### Nhận xét khi n tăng gấp đôi

- pop(0): thời gian có xu hướng tăng khoảng 4 lần vì tổng độ phức tạp là O(n²).
- remove_first: thời gian có xu hướng tăng khoảng 2 lần vì tổng độ phức tạp là O(n).
- Số đo thực tế có thể chênh lệch do CPU, hệ điều hành, phiên bản Python và các tiến trình đang chạy.

## 4. Phân tích bộ nhớ

Công thức đo:

- Bộ nhớ mỗi ô list:

  (sys.getsizeof([0] \* 1000) - sys.getsizeof([])) / 1000

- Bộ nhớ mỗi node:

  sys.getsizeof(Node(0)) + sys.getsizeof(Node(0).**dict**)

Kết quả trên máy:

- List: [Điền kết quả] byte/phần tử.
- Node: [Điền kết quả] byte/node.

### Vì sao node tốn bộ nhớ hơn?

- Một ô list chủ yếu lưu tham chiếu đến đối tượng dữ liệu.
- Một node có đối tượng Node, tham chiếu đến value và tham chiếu next.
- Node còn có dictionary **dict** để lưu các thuộc tính như value và next.
- Vì vậy, một node thường tốn bộ nhớ hơn một ô list.

### Chênh lệch bộ nhớ với 40.000 phần tử

Công thức:

(40.000 × (số byte mỗi node - số byte mỗi ô list)) / 1024

Kết quả: [Điền kết quả] KiB.

Lưu ý: Đây là phép so sánh theo công thức của đề bài, không tính bộ nhớ của chính các giá trị được lưu trong cấu trúc dữ liệu.

## 5. Kết luận

Danh sách liên kết đơn phù hợp với hàng đợi chuyển tiền của Agribank vì nghiệp vụ thường xuyên thêm lệnh ở cuối và lấy lệnh ở đầu. Cả hai thao tác đều có độ phức tạp O(1) khi danh sách duy trì head và tail.

Tuy nhiên, mỗi node tốn bộ nhớ hơn một ô list do phải lưu thêm thông tin liên kết và thuộc tính của đối tượng.

Với hệ thống có số lượng lệnh chờ lớn và thường xuyên xử lý từ đầu hàng đợi, danh sách liên kết đơn giúp cải thiện thời gian xử lý đáng kể. Cần cân nhắc thêm chi phí bộ nhớ khi triển khai ở quy mô lớn.
