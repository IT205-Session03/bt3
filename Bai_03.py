print("--- HỆ THỐNG NHẬP LIỆU NHÂN SỰ ---")

for i in range(1, 4):
    print(f"Nhập thông tin nhân viên {i}:")
    id_employee = input("Nhập mã nhân viên:")
    name_employee = input("Nhập họ và tên:")
    working_department = input("Nhập phòng ban công tác:")
    
    if ((id_employee == " " or id_employee == "") and (name_employee == " " or name_employee == "")):
        print("[CẢNH BÁO] Dữ liệu mã và tên đều không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    elif (id_employee == " " or id_employee == ""):
        print("[CẢNH BÁO] Dữ liệu mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    elif (name_employee == " " or name_employee == ""):
        print("[CẢNH BÁO] Dữ liệu tên không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    else:
        print(f"--- THÔNG TIN NHÂN VIÊN {i}---")
        print(f"Mã nhân viên: {id_employee}")
        print(f"Họ và tên: {name_employee}")
        print(f"Phòng ban công tác: {working_department}")
        print("-----------------------------------------")