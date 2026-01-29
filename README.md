# Python Banking System Simulation 

Một hệ thống mô phỏng ngân hàng console-based, áp dụng kiến trúc **MVC** và lập trình hướng đối tượng (**OOP**) bằng ngôn ngữ Python.

## Tính năng chính
- **Quản lý tài khoản:** Tạo tài khoản mới, phân loại tài khoản Thường và VIP.
- **Giao dịch:** Gửi tiền, Rút tiền với logic kiểm tra số dư chặt chẽ.
- **Hệ thống VIP:** - Kế thừa từ tài khoản thường.
  - Tự động tích điểm thưởng (Loyalty Points) khi giao dịch gửi tiền.
- **Lưu trữ dữ liệu:** Tự động lưu trạng thái (Persist State) vào file JSON, không mất dữ liệu khi tắt ứng dụng.
- **Kiến trúc MVC:** Tách biệt rõ ràng giữa Dữ liệu (Model), Giao diện (View) và Điều khiển (Controller).

## Công nghệ sử dụng
- **Language:** Python 
- **Architecture:** MVC Pattern, OOP (Inheritance, Polymorphism, Encapsulation)
- **Data Storage:** JSON
- **Testing:** Unittest

## Hướng dẫn cài đặt & Chạy
1. Clone dự án về máy:
   ```bash
   git clone [https://github.com/demthiy/python-banking-system.git](https://github.com/demthiy/python-banking-system.git)
