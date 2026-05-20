print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Khởi tạo biến tổng tiền
total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    # Nhập mức lương
    salary = int(input("Nhập mức lương (VNĐ): "))

    # Cộng dồn vào tổng quỹ lương
    total_budget = total_budget + salary

# In kết quả sau khi nhập xong 3 nhân viên
print("KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")