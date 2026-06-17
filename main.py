class CoffeeOrder:
    vat_rate = 0.10  # Thuế VAT mặc định

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # đóng gói (private)

    # Thêm món
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Chỉ cho đọc, không cho sửa
    @property
    def total_amount(self):
        return self.__total_amount

    # Tính tiền sau VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Cập nhật VAT cho toàn bộ hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# ❌ Thử gian lận
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể gán đè tổng tiền!")

# ✅ Cập nhật VAT toàn hệ thống
CoffeeOrder.update_vat_rate(0.08)

# In kết quả
print("Tổng tiền Bàn 1:", order_table1.calculate_final_bill())
print("Tổng tiền Bàn 2:", order_table2.calculate_final_bill())

print("VAT Bàn 1:", order_table1.vat_rate)
print("VAT Bàn 2:", order_table2.vat_rate)