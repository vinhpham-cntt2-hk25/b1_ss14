# Hàm tính tổng tiền đơn hàng (Đã sửa: Sử dụng return thay vì print)
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total  # Trả kết quả về để tái sử dụng

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền (Đã sửa: Truyền đúng thứ tự tham số price, discount, shipping_fee)
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

# In ra kết quả cuối cùng cho khách hàng
print("Khách hàng cần thanh toán:", final_payment)