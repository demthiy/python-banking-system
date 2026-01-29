# controllers.py
import models
import views


class BankController:
    def __init__(self):
        self.account = models.load_data()  # Tự động tải dữ liệu khi khởi động

    def run(self):
        views.show_welcome()
        while True:
            choice = views.show_menu_main(self.account is not None)

            if choice == '1':
                self.create_account()
            elif choice == '2':
                if self.account:
                    self.transaction_session()
                else:
                    views.show_message("Vui lòng đăng ký trước!")
            elif choice == '3':
                models.save_data(self.account)
                views.show_message("Đã lưu dữ liệu. Tạm biệt!")
                break
            else:
                views.show_message("Lựa chọn sai!")

    def create_account(self):
        ten, tien, is_vip = views.get_account_info()
        if ten:
            if is_vip:
                self.account = models.VipAccount(ten, tien)
            else:
                self.account = models.Account(ten, tien)
            views.show_message("Tạo tài khoản thành công!")

    def transaction_session(self):
        while True:
            # Lấy thông tin phụ (nếu là VIP thì hiện điểm)
            extra = ""
            if isinstance(self.account, models.VipAccount):
                extra = f"| Điểm: {self.account.diem_thuong}"

            cmd = views.show_menu_transaction(self.account.ten, self.account.so_du, extra)

            if cmd == 'a':
                amount = views.get_amount("gửi")
                success, msg = self.account.gui_tien(amount)
                views.show_message(msg)
            elif cmd == 'b':
                amount = views.get_amount("rút")
                success, msg = self.account.rut_tien(amount)
                views.show_message(msg)
            elif cmd == 'c':
                views.show_history(self.account.lich_su)
            elif cmd == 'd':
                break