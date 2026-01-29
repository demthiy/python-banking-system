# views.py
def show_welcome():
    print("\n=== HỆ THỐNG NGÂN HÀNG MVC ===")

def show_menu_main(has_account):
    print(f"\nTrạng thái: {'Đã đăng nhập' if has_account else 'Chưa có tài khoản'}")
    print("1. Đăng ký tài khoản")
    print("2. Đăng nhập / Giao dịch")
    print("3. Lưu & Thoát")
    return input("Chọn chức năng: ")

def get_account_info():
    ten = input("Nhập tên chủ tài khoản: ")
    vip = input("Mở thẻ VIP? (y/n): ").lower() == 'y'
    try:
        tien = float(input("Nhập số dư đầu: "))
        return ten, tien, vip
    except ValueError:
        print(">> Lỗi: Tiền phải là số!")
        return None, None, None

def show_menu_transaction(account_name, balance, extra_info=""):
    print(f"\n--- Giao dịch ({account_name} | {balance} VND {extra_info}) ---")
    print("a. Gửi Tiền")
    print("b. Rút Tiền")
    print("c. Xem Lịch sử")
    print("d. Quay về")
    return input("Chọn: ").lower()

def get_amount(label):
    try:
        return float(input(f"Nhập số tiền {label}: "))
    except ValueError:
        return 0

def show_message(msg):
    print(f">> Thông báo: {msg}")

def show_history(history):
    print("\n--- NHẬT KÝ ---")
    for log in history:
        print(log)