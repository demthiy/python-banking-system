# models.py
import json
import os

DATA_FILE = "bank_data.json"

class Account:
    def __init__(self, ten, so_du=0, lich_su=None):
        self.ten = ten
        self.so_du = so_du
        self.lich_su = lich_su if lich_su else [f"Mở tài khoản: +{so_du}"]

    def gui_tien(self, so_tien):
        if so_tien <= 0: return False, "Số tiền phải > 0"
        self.so_du += so_tien
        self.lich_su.append(f"Gửi tiền: +{so_tien}")
        return True, "Gửi thành công"

    def rut_tien(self, so_tien):
        if 0 < so_tien <= self.so_du:
            self.so_du -= so_tien
            self.lich_su.append(f"Rút tiền: -{so_tien}")
            return True, "Rút thành công"
        return False, "Số dư không đủ hoặc lỗi nhập liệu"

    def to_dict(self):
        return {"type": "normal", "ten": self.ten, "so_du": self.so_du, "lich_su": self.lich_su}

class VipAccount(Account):
    def __init__(self, ten, so_du=0, lich_su=None, diem_thuong=0):
        super().__init__(ten, so_du, lich_su)
        self.diem_thuong = diem_thuong

    def gui_tien(self, so_tien):
        status, msg = super().gui_tien(so_tien)
        if status:
            diem = int(so_tien / 1000)
            self.diem_thuong += diem
            return True, f"Gửi thành công (+{diem} điểm thưởng)"
        return status, msg

    def to_dict(self):
        data = super().to_dict()
        data.update({"type": "vip", "diem_thuong": self.diem_thuong})
        return data

# Hàm hỗ trợ lưu/đọc file (Data Access Logic)
def save_data(account):
    if account:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(account.to_dict(), f, indent=4)

def load_data():
    if not os.path.exists(DATA_FILE): return None
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if data["type"] == "vip":
            return VipAccount(data["ten"], data["so_du"], data["lich_su"], data["diem_thuong"])
        return Account(data["ten"], data["so_du"], data["lich_su"])
    except: return None