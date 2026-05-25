raw_input_data = "   nguyEN van an ; 2004   "

choice = 0

while choice != 4:

    print("""
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
""")

    choice = int(input("Nhập lựa chọn của bạn (1-4): ")).strip()

    match choice:

        case 1:

            print("=== DỮ LIỆU GỐC ===")
            print(raw_input_data)

        case 2:

            print("=== THÔNG TIN THÀNH VIÊN ===")

            parts = raw_input_data.split(";")

            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()

            age = 2026 - int(birth_year)

            print(f"Họ tên : {full_name}")
            print(f"Năm sinh : {birth_year}")
            print(f"Tuổi : {age}")

        case 3:

            print("=== THẺ THÀNH VIÊN ===")

            parts = raw_input_data.split(";")

            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()

            name_parts = full_name.split()

            first_name = name_parts[-1]
            last_name = name_parts[0]

            middle_name = ""

            if len(name_parts) > 2:
                middle_name = name_parts[1]

            email = (last_name[0] + middle_name[0] + first_name).lower() + "@company.com"

            member_id = first_name.upper() + birth_year[-2:]

            print("=" * 35)
            print(f'{"THẺ THÀNH VIÊN":^35}')
            print("=" * 35)

            print(f'Họ tên: {full_name}')
            print(f'Tuổi": {2026 - int(birth_year)}')
            print(f'Email: {email}')
            print(f'Mã ID: {member_id}')

            print("=" * 35)

        case 4:

            print("Thoát chương trình")

        case _:

            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")