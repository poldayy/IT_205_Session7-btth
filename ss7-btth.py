is_start = 1
while is_start:
    print("===== HỆ THỐNG XỬ LÝ SINH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("====================================")
    

    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    raw_input = "   nGuyen vaN aN  ;  2004   "

    match choice:
        case 1:
            print()
            print(f"Chuỗi dữ liệu gốc hiện tại: \n{raw_input}")
            print()
        case 2:
            print()
            data = raw_input.strip().split(";")
            full_name = data[0].title()
            born_year = data[1]
            age = 2026 - int(born_year)
            print(f"Họ và tên: {full_name} \nTuổi hiện tại: {age}")
            print()
        case 3:
            print()
            data = raw_input.strip().title().split(";")
            full_name = data[0].lower().split(" ")
            born_year = data[1].strip()
            first_name = full_name[0]
            middle_name = full_name[1]
            main_name = full_name[2]

            email = first_name[0] + middle_name[0] + main_name[0] + "@company.com"
            id = main_name.upper() + born_year[2:]
            print("==============================")
            print("     THẺ THÀNH VIÊN MỚI      ")
            print("==============================")

            print(f"Họ và tên: {data[0]}\nMã ID    : {id}\nEmail    : {email}")

            print("==============================")
            print()
        case 4:
            print()
            print("Chương trình đã dừng!")
            print()
            is_start = 0
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")