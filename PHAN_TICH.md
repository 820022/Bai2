# Phân tích và thiết kế giải pháp: Định dạng tiền tệ trên biên lai MoMo

## 1. Phân tích Input / Output

### Hàm `format_money(amount)`
* **Input:** `amount` (`int`) — số tiền nguyên (có thể dương, bằng 0 hoặc âm).
* **Output:** `str` — chuỗi biểu diễn số tiền có dấu chấm (`.`) ngăn cách mỗi nhóm 3 chữ số từ phải sang trái.
* **Các trường hợp & Bẫy dữ liệu:**
  * *Trường hợp thường:* `1234567` $\rightarrow$ `"1.234.567"`, `45000` $\rightarrow$ `"45.000"`.
  * *Bẫy 1 (Số dưới 1.000):* `0` $\rightarrow$ `"0"`, `7` $\rightarrow$ `"7"`, `950` $\rightarrow$ `"950"` (không có dấu chấm).
  * *Bẫy 2 (Nhóm có chữ số 0 ở đầu):* `1005` $\rightarrow$ `"1.005"`, `1000005` $\rightarrow$ `"1.000.005"` (mọi nhóm phía sau nhóm đầu tiên luôn đệm đủ 3 chữ số bằng `'0'`).
  * *Bẫy 3 (Số âm):* `-1500000` $\rightarrow$ `"-1.500.000"`, `-999` $\rightarrow$ `"-999"` (dấu `-` nằm ở đầu, không có dấu chấm xen giữa `-` và chữ số).
  * *Bẫy 4 (Số rất lớn):* `2500000000` $\rightarrow$ `"2.500.000.000"`.

### Hàm `receipt_line(name, amount)`
* **Input:**
  * `name` (`str`) — tên người nhận lấy từ danh bạ (có thể chứa khoảng trắng thừa ở đầu, cuối, giữa các từ hoặc chỉ toàn khoảng trắng/rỗng).
  * `amount` (`int`) — số tiền giao dịch.
* **Output:** `str` — dòng thông báo biên lai theo mẫu `"Chuyển tiền cho <tên>: <số tiền>đ"`.
* **Các trường hợp & Bẫy dữ liệu:**
  * *Trường hợp thường:* `("  Nguyễn   Văn   An ", 1005000)` $\rightarrow$ `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`.
  * *Bẫy 5 (Tên người nhận trống/toàn dấu cách):* `("   ", 20000)` hoặc `("", 20000)` $\rightarrow$ `"Chuyển tiền cho Không rõ người nhận: 20.000đ"`.

---

## 2. Trả lời ba câu hỏi kiểm tra đệ quy (Lesson 01)

Áp dụng cho hàm đệ quy lõi xử lý số nguyên không âm `amount >= 0`:

1. **Trường hợp cơ sở (Base Case) là gì?**
   * Khi `amount < 1000` (tức số có từ 1 đến 3 chữ số, từ `0` đến `999`), hàm trả về trực tiếp `str(amount)` vì không cần chèn thêm dấu chấm phân tách.
2. **Phần ghép từ kết quả nhỏ hơn ra sao?**
   * Với `amount >= 1000`, tách số thành phần đầu `head = amount // 1000` và 3 chữ số cuối `tail = amount % 1000`.
   * Gọi đệ quy để định dạng `head`, chuyển `tail` thành chuỗi và đệm thêm ký tự `'0'` bên trái nếu độ dài chưa đủ 3 (ví dụ `5` $\rightarrow$ `"005"`, `0` $\rightarrow$ `"000"`), sau đó ghép lại: `format_non_negative(head) + "." + tail_str`.
3. **Mỗi lần gọi tiến về trường hợp cơ sở thế nào?**
   * Mỗi lần gọi đệ quy truyền vào tham số mới là `amount // 1000`. Vì `amount >= 1000`, giá trị này giảm đi ít nhất 1000 lần (mất đi 3 chữ số cuối) và luôn nhỏ hơn `amount`, đảm bảo chắc chắn sẽ giảm xuống dưới `1000` sau hữu hạn bước.

---

## 3. Thiết kế giải pháp & Chạy tay `format_money(1005000)`

### Quá trình chạy tay (Trace) với `amount = 1005000`:

| Bước gọi | `amount` đầu vào | Phần đầu (`amount // 1000`) | 3 chữ số cuối (`amount % 1000`) | Chuỗi 3 chữ số cuối đã đệm `'0'` | Chuỗi trả về khi quay lên |
| :---: | :---: | :---: | :---: | :---: | :--- |
| Lời gọi 1 | `1005000` | `1005` | `0` | `"000"` | `"1.005" + "." + "000"` = **`"1.005.000"`** |
| Lời gọi 2 | `1005` | `1` | `5` | `"005"` | `"1" + "." + "005"` = **`"1.005"`** |
| Lời gọi 3 *(Base case)* | `1` | *(dừng, `< 1000`)* | — | — | **`"1"`** |

### Giải thích vì sao cách viết nhanh lại cho ra `"1.5.0"`:
* Khi thực hiện phép chia lấy dư `amount % 1000`, giá trị trả về là kiểu số nguyên (`int`), nên các chữ số `0` đứng đầu nhóm bị mất đi: `1005 % 1000` cho ra số `5` (chứ không phải `"005"`), và `1005000 % 1000` cho ra số `0` (chứ không phải `"000"`).
* Cách viết nhanh chuyển thẳng số dư sang chuỗi bằng `str(amount % 1000)` mà không đệm đủ 3 chữ số nên ghép thành `"1" + "." + "5" + "." + "0"` = `"1.5.0"`.

---

## 4. Vị trí xử lý số âm

* **Nên xử lý trước khi đệ quy** (tại điểm bắt đầu của hàm `format_money(amount)`): nếu `amount < 0`, ta trả về `"-"` nối với kết quả đệ quy của `-amount` (ví dụ `return "-" + _format_positive(-amount)`).
* **Lý do:**
  1. **Tránh sai lệch phép chia/dư trong Python:** Trong Python, phép chia nguyên `//` làm tròn xuống âm vô cực (ví dụ `-5 // 1000 == -1` và `-5 % 1000 == 995`), làm hỏng hoàn toàn logic tách nhóm 3 chữ số và gây lặp vô tận nếu không cẩn thận.
  2. **Tránh lỗi dấu chấm ở số âm 3 chữ số:** Nếu đưa `-999` vào đệ quy mà không tách dấu `-`, trường hợp cơ sở `amount < 1000` có thể bị nhầm lẫn hoặc sinh ra chuỗi lỗi như `"-.999"`. Tách dấu `-` ngay từ đầu giúp phần đệ quy chỉ làm việc thuần túy trên số nguyên không âm (`>= 0`).

---

## 5. Số lời gọi đệ quy và nguy cơ `RecursionError`

* **Số lời gọi đệ quy:** Một số tiền có $d$ chữ số sẽ được chia thành $\lceil d / 3 \rceil$ nhóm 3 chữ số, do đó cần đúng **$\lceil d / 3 \rceil$ lời gọi đệ quy** (ví dụ số có 10 chữ số như `2.500.000.000` chỉ cần $\lceil 10 / 3 \rceil = 4$ lời gọi).
* **Có cần lo `RecursionError` không?**
  * **Không cần lo.** Giới hạn ngăn xếp đệ quy mặc định của Python là 1.000 lời gọi. Để chạm tới ngưỡng này, số tiền phải có tới ~3.000 chữ số ($10^{3000}$), vượt xa mọi giá trị giao dịch tài chính thực tế trên thế giới.

---

## 6. So sánh hướng tiếp cận xử lý chuỗi `str(amount)` từ phải sang

* **Có cần đệ quy không?** **Không cần.** Có thể dùng vòng lặp duyệt lùi từng bước 3 ký tự từ cuối chuỗi về đầu (hoặc cắt lát chuỗi - string slicing).
* **Ưu điểm so với cách chia cho 1000:**
  * Trực quan về mặt xử lý văn bản, tự nhiên giữ nguyên các chữ số `'0'` ở đầu mỗi nhóm 3 ký tự mà không cần bước đệm `'0'` thủ công.
* **Nhược điểm so với cách chia cho 1000:**
  * Tốn thêm bộ nhớ phụ để tạo chuỗi trung gian và phải xử lý chỉ số cắt chuỗi (index slicing) cẩn thận để tránh cắt nhầm vào ký tự dấu `'-'` ở đầu chuỗi đối với số âm.

---

## 7. Bộ dữ liệu kiểm thử (Test Cases)

| STT | Bẫy phủ | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật | Đánh giá |
| :---: | :---: | :--- | :--- | :--- | :---: |
| 1 | Bẫy 1 (`< 1000`) | `format_money(0)` | `"0"` | `"0"` | Đạt |
| 2 | Bẫy 1 (`< 1000`) | `format_money(950)` | `"950"` | `"950"` | Đạt |
| 3 | Bẫy 2 (số `0` đầu nhóm) | `format_money(1005000)` | `"1.005.000"` | `"1.005.000"` | Đạt |
| 4 | Bẫy 3 (số âm) | `format_money(-1500000)` | `"-1.500.000"` | `"-1.500.000"` | Đạt |
| 5 | Bẫy 3 (số âm `< 1000`) | `format_money(-999)` | `"-999"` | `"-999"` | Đạt |
| 6 | Bẫy 4 (số rất lớn) | `format_money(2500000000)` | `"2.500.000.000"` | `"2.500.000.000"` | Đạt |
| 7 | Bẫy 5 (tên trống) | `receipt_line("   ", 20000)` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | Đạt |

---

## 8. Độ phức tạp thuật toán (Big-O)

* **Theo số chữ số $d$:** **$O(d)$** (tuyến tính theo độ dài chữ số). Hàm thực hiện $\lceil d / 3 \rceil$ lời gọi đệ quy, mỗi bước xử lý chuỗi cố định 3 ký tự nên tổng thời gian tỉ lệ thuận với $d$.
* **Theo giá trị $n$ của số tiền:** **$O(\log_{10} n)$** (hay viết gọn là **$O(\log n)$**).
* **Vì sao hai cách ghi đều đúng?**
  * Số chữ số $d$ của một số nguyên dương $n$ có mối liên hệ toán học trực tiếp với giá trị của $n$ thông qua công thức $d = \lfloor \log_{10}(n) \rfloor + 1$. Do đó, $O(d)$ và $O(\log n)$ biểu diễn cùng một tốc độ tăng trưởng của thuật toán, chỉ khác nhau ở biến dùng làm tham chiếu (kích thước biểu diễn đầu vào $d$ hay độ lớn giá trị $n$).
