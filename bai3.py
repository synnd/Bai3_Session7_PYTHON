# #input 
# raw_data : chuỗi chứa thông tin nhân viên đc ngăn các bằng | 
# lựa chọn của người dùng từ menu 
# từ khóa tìm kiếm người dùng nhập vào

# # output
# chức nắng 1: Chuỗi raw_data nguyên bản
# chức năng 2 : Dữ liệu được chuẩn hóa
# chức năng 3 : thông tin của nhân viên đc tìm thấy, hoặc thông báo không tìm thấy
# chức năng 4 : Thoát chương trình
# lựa chọn không hợp lệ : báo lỗi

# giải pháp :
# sử dụng vòng lặp while True để hiển thị menu 
# sử dụng split() để tách danh sách nhân viên và từng thuộc tish của nhân viên đó
# chuản hóa dữ liệu bằng : strip(), upper(), title()
# Xóa dấu gạch ngang bằng .replace('-', '')
# kiểm tra số điện thoại bằng .isdigit()
# cắt chuỗi để che 6 số đầu

# Luồng xử lí
# khới taoj biến lưu dữ liệu gốc raw_data
# bắt đầu vòng lặp in menu

# sử dụng câu lệnh if elif để rẽ nhánh xử lí

# chwucs năng 1 : in biến lưu dữ liệu gốc raw_data
# chwucs năng 2: chuẩn hóa dữ liệu
#     cắt chuỗi split('|')
#     dùng for duyệt từng nhân viên
#     cắt chuỗi split(';')
#     nếu đủ 4 trường thông tin thì tiến hành chuẩn hóa dữ liệu
#     ktra số đt hợp lệ: nếu hợp lệ thì che 6 số đầu, không hợp lệ thì báo lỗi
#     in kết quả
# chức năng 3: tìm kiếm nhân viên
#     yêu cầu người dùng nhập ID
#     cắt chuỗi raw_data để kaasy danh sách nhân viên
#     tạo biến cờ is_found để biết là có tìm thấy nhân viên không
#     dùng for để duyệt từng nhân viên
#     cắt chuỗi lấy phần mã nhân viên để đi so sánh
#     nếu giống với ID người dùng nhập thì in danh sách chi tiết, is_found= True , break
#     nếu biến cờ is_found=  False sau khi duyệt => in ra khoogn tìm thấy

# chức nahwng 4 : thoát chương trình.

 # Khởi tạo dữ liệu gốc
raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


while True:
    
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    
    
    choice = int(input("Vui lòng chọn chức năng (1-4): ")).strip()

    if choice == 1:
        print("\n--- Dữ liệu gốc ---")
        print(raw_data)
        
    elif choice == 2:
        print("\n--- Báo cáo dữ liệu nhân sự đã chuẩn hóa ---")
        print(f"{'ID':<10} | {'Họ Tên':<20} | {'Số Điện Thoại':<15} | {'Phòng Ban':<10}")

    
        employees = raw_data.split('|')
        
        for emp in employees:
            fields = emp.split(';') 
            
            if len(fields) == 4: 
                emp_id = fields[0].strip().upper()
                emp_name = fields[1].strip().title()
                emp_dept = fields[3].strip().upper()
                phone = fields[2].strip().replace('-', '')
                if phone.isdigit():
                    phone = "******" + phone[6:]
                else:
                    phone = "Invalid Format"
                print(f"{emp_id:<10} | {emp_name:<20} | {phone:<15} | {emp_dept:<10}")

    elif choice == 3:
        search_id = input("\nNhập mã nhân viên cần tìm (Ví dụ: emp-002): ").strip().upper()
        
        employees = raw_data.split('|')
        is_found = False 
        
        for emp in employees:
            fields = emp.split(';')
            
            if len(fields) == 4:
                emp_id = fields[0].strip().upper()
                
                if emp_id == search_id: 
                    emp_name = fields[1].strip().title()
                    emp_dept = fields[3].strip().upper()
                    
                    phone = fields[2].strip().replace('-', '')
                    if phone.isdigit():
                        phone = "******" + phone[6:]
                    else:
                        phone = "Invalid Format"
                    
                    print("\n--- Thông tin nhân viên ---")
                    print("Mã ID         :", emp_id)
                    print("Họ Tên        :", emp_name)
                    print("Số Điện Thoại :", phone)
                    print("Phòng Ban     :", emp_dept)
                    
                    is_found = True
                    break 
                    
        if is_found == False:
            print("\nKhông tìm thấy nhân viên.")

    elif choice == 4:
        print("\nThoát chương trình. Tạm biệt!")
        break 
        
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")