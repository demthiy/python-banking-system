# tests.py
import unittest
from models import Account, VipAccount


class TestBankSystem(unittest.TestCase):

    # Test cho tài khoản thường
    def test_account_deposit(self):
        acc = Account("Test User", 1000)
        status, msg = acc.gui_tien(500)
        self.assertTrue(status)
        self.assertEqual(acc.so_du, 1500)  # 1000 + 500 = 1500

    def test_account_withdraw_success(self):
        acc = Account("Test User", 2000)
        status, msg = acc.rut_tien(500)
        self.assertTrue(status)
        self.assertEqual(acc.so_du, 1500)

    def test_account_withdraw_fail(self):
        acc = Account("Test User", 100)
        status, msg = acc.rut_tien(500)  # Rút quá số dư
        self.assertFalse(status)
        self.assertEqual(acc.so_du, 100)  # Số dư phải giữ nguyên

    # Test cho tài khoản VIP (Tính năng tích điểm)
    def test_vip_points(self):
        # VIP khởi tạo 0 điểm
        vip = VipAccount("VIP User", 0, diem_thuong=0)

        # Gửi 2000 -> hy vọng được 2 điểm (Logic: 1000đ = 1 điểm)
        vip.gui_tien(2000)

        self.assertEqual(vip.so_du, 2000)
        self.assertEqual(vip.diem_thuong, 2)  # Kiểm tra xem có tích điểm đúng không


if __name__ == '__main__':
    unittest.main()