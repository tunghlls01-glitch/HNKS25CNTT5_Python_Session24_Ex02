"""
1. Hậu quả ai cũng có thể sửa được nếu points tự do (public)
2. dùng @property để kiếm soát gán __points
3. self trong is_eligible_for_voucher là dư thừa: Vì hàm không sửa dụng self, chỉ sử lý input bill_amount
4. @staticmethod để gọi trực tiếp từ Class
5. Khác nhau giữa @staticmethod và @classmethod
    @staticmethod:
        Không dùng self hoặc cls
        Hàm độc lập trong class
    @classmethod:
        Có cls
        Dùng để sửa hoặc truy cập class attribute
"""
# Hệ thống Thẻ thành viên Rikkei Coffee
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0  # Lỗ hổng 1: Thuộc tính public, không có kiểm duyệt
        self.points = points 
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    # Lỗ hổng 2: Hàm tiện ích nhưng lại bị ép phải dùng 'self'
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000
    @property
    def points(self):
        return self.__points

    @points.setterVì hàm không sửa dụng self 
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            return
        self.__points = value
# --- KỊCH BẢN THAO TÁC LỖI CỦA THU NGÂN ---

card1 = MemberCard("Le Van C", 100)

# 1. Thu ngân gõ nhầm, gán điểm thành số âm hoặc chuỗi
card1.points = -50 
# card1.points = "một trăm" (Sẽ gây crash hệ thống nếu chạy)

# 2. Thu ngân muốn kiểm tra nhanh một hóa đơn 250k có được tặng voucher không
# Phải gọi qua object card1 (rất vô lý vì hóa đơn này của một khách vãng lai)
result = card1.is_eligible_for_voucher(250000) 

# Nếu thu ngân cố tình gọi trực tiếp từ Class sẽ bị lỗi TypeError:
# MemberCard.is_eligible_for_voucher(250000) 

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")