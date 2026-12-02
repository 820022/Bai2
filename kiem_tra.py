from dinh_dang_tien import format_money, receipt_line


def run_tests():
    # Mục 1: Bẫy 1 - Số dưới 1.000
    assert format_money(0) == "0"
    assert format_money(7) == "7"
    assert format_money(950) == "950"
    print("[PASS] Mục 1: Số dưới 1.000 chính xác.")

    # Mục 2: Bẫy 2 - Nhóm có chữ số 0 ở đầu
    assert format_money(1000) == "1.000"
    assert format_money(1005) == "1.005"
    assert format_money(1005000) == "1.005.000"
    assert format_money(1000005) == "1.000.005"
    print("[PASS] Mục 2: Các nhóm có chữ số 0 ở đầu chính xác.")

    # Mục 3: Bẫy 3 - Số âm
    assert format_money(-999) == "-999"
    assert format_money(-1000) == "-1.000"
    assert format_money(-1005) == "-1.005"
    assert format_money(-1500000) == "-1.500.000"
    print("[PASS] Mục 3: Số âm chính xác.")

    # Mục 4: Bẫy 4 - Số rất lớn (hàng tỷ)
    assert format_money(1234567) == "1.234.567"
    assert format_money(2500000000) == "2.500.000.000"
    print("[PASS] Mục 4: Số lớn hàng tỷ chính xác.")

    # Mục 5: Định dạng tên người nhận & Bẫy 5 - Tên trống
    assert receipt_line("Nguyễn Văn An", 45000) == "Chuyển tiền cho Nguyễn Văn An: 45.000đ"
    assert receipt_line("   Trần   Thị   Bình  ", 1005000) == "Chuyển tiền cho Trần Thị Bình: 1.005.000đ"
    assert receipt_line("", 20000) == "Chuyển tiền cho Không rõ người nhận: 20.000đ"
    assert receipt_line("     ", 20000) == "Chuyển tiền cho Không rõ người nhận: 20.000đ"
    print("[PASS] Mục 5: Dòng biên lai và xử lý tên người nhận chính xác.")

    # Mục 6: Kiểm tra biên lai hoàn tiền (số âm)
    assert receipt_line("Lê Minh", -50000) == "Chuyển tiền cho Lê Minh: -50.000đ"
    print("[PASS] Mục 6: Biên lai hoàn tiền (số âm) chính xác.")

    print("\n>>> CHÚC MỪNG! ĐÃ ĐẠT TẤT CẢ 6 MỤC KIỂM TRA! <<<")


if __name__ == "__main__":
    run_tests()
