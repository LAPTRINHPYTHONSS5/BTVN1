# 4.1. Nhập số lượng nhân viên
num_employees = int(input("Nhập số lượng nhân viên: "))

for i in range(num_employees):
    print(f"\nNhập thông tin nhân viên thứ {i+1}:")
    name = input("Nhập tên nhân viên: ")
    days_worked = int(input("Nhập số ngày làm: "))

    # 4.3. Kiểm tra dữ liệu hợp lệ
    if days_worked < 0 or days_worked > 22:
        print("Dữ liệu không hợp lệ")
        continue # Bỏ qua nhân viên này

    # 4.4. Kiểm tra nhân viên nghỉ toàn bộ
    if days_worked == 0:
        print(f"{name}: Nhân viên nghỉ toàn bộ tháng")
        continue

    # 4.5. Hiển thị biểu đồ ngày làm việc (Dùng nested loop)
    # In tên và dấu *
    print(f"{name}: ", end="")
    for j in range(days_worked):
        print("*", end="")
    print() # Xuống dòng sau khi in xong dấu *

    # 4.6. Thống kê mức độ làm việc
    if days_worked >= 18:
        print("Làm việc chăm chỉ")
    elif days_worked < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")