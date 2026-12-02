def _format_non_negative(amount):
    # Trường hợp cơ sở: số có ít hơn 4 chữ số (0 đến 999) giữ nguyên
    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu (bỏ 3 chữ số cuối) và nối với 3 chữ số cuối
    head = amount // 1000
    tail = amount % 1000

    # Đệm thêm chữ số '0' ở đầu nếu nhóm 3 chữ số cuối nhỏ hơn 100
    if tail < 10:
        tail_str = "00" + str(tail)
    elif tail < 100:
        tail_str = "0" + str(tail)
    else:
        tail_str = str(tail)

    return _format_non_negative(head) + "." + tail_str


def format_money(amount):
    # Xử lý số âm trước khi gọi đệ quy để tránh sai lệch phép chia nguyên // và %
    if amount < 0:
        return "-" + _format_non_negative(-amount)
    return _format_non_negative(amount)


def receipt_line(name, amount):
    # Loại bỏ khoảng trắng thừa ở hai đầu và giữa các từ
    words = name.split()
    if not words:
        clean_name = "Không rõ người nhận"
    else:
        clean_name = " ".join(words)

    formatted_amount = format_money(amount)
    return f"Chuyển tiền cho {clean_name}: {formatted_amount}đ"


if __name__ == "__main__":
    for val in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000, -1500000):
        print(format_money(val))
    print(receipt_line("  Nguyễn   Văn  An  ", 1005000))
    print(receipt_line("   ", 20000))
