employee_count = 0

while employee_count <= 0:

    employee_count = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )

    if employee_count <= 0:
        print("Lỗi: Số lượng nhân sự phải lớn hơn 0!")

print("Ghi nhận thành công.")