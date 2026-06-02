# Biến toàn cục lưu tổng điểm hiện tại
total_points = 100

# Hàm nhận vào điểm cũ và điểm thưởng, trả về tổng mới
def add_reward_points(current_total, points_earned):
    print(f"Đã cộng thêm {points_earned} điểm.")
    return current_total + points_earned

# Gọi hàm và gán kết quả trả về cho biến toàn cục
total_points = add_reward_points(total_points, 50)

# In kết quả
print(f"Tổng điểm hiện tại của khách hàng: {total_points}")

# ở dòng 2 là biến toàn cục
# khhi gán cái total thì nó coi là 1 biến mới
# chỉ cham chiếu đến biến bên ngoài
# cách 1 dùng global total ở đầu hàm
#cách 2 chỉ cần trả về tổng mới bằng return
