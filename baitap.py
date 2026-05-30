
student_list = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
]

while True:
    print("\n====== SYSTEM QUẢN LÝ SINH VIÊN ======")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB (Số lượng Giỏi/Khá/TB/Yếu)")
    print("8. Liệt kế sinh viên có điểm TB Cao nhất / Thấp nhất")
    print("9. Phân loại học lực sinh viên")
    print("10. Thoát chương trình")
    print("=======================================")
    
    choice_input = input("Mời bạn chọn chức năng (1-10): ").strip()
    
    if not choice_input.isdigit():
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10!")
        continue
        
    choice = int(choice_input)
    if choice < 1 or choice > 10:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 10!")
        continue
        
    if choice == 1:
        if len(student_list) == 0:
            print("\nDanh sách phát hiện đang trống!")
        else:
            print("\n" + "="*80)
            print(f"{'DANH SÁCH SINH VIÊN HIỆN TẠI':^80}")
            print("="*80)
            print(f"{'STT':<4} | {'MÃ SV':<7} | {'HỌ VÀ TÊN':<20} | {'TOÁN':<5} | {'LÝ':<5} | {'HÓA':<5} | {'ĐIỂM TB':<7} | {'XẾP LOẠI'}")
            print("-"*80)
            
            for index, sv in enumerate(student_list, start=1):
                print(f"{index:<4} | {sv['id']:<7} | {sv['ten']:<20} | {sv['diem_toan']:<5} | {sv['diem_ly']:<5} | {sv['diem_hoa']:<5} | {sv['diem_tb']:<7.2f} | {sv['xep_loai']}")
            print("="*80)
            
    elif choice == 2:

        print("\n--- THÊM MỚI SINH VIÊN ---")
        input_id = input("Nhập mã sinh viên (Mã SV): ").strip().upper()
        if input_id == "":
            print("[Lỗi] Mã sinh viên không được để trống!")
            continue
            
        is_duplicate = False
        for sv in student_list:
            if sv["id"] == input_id:
                is_duplicate = True
                break
        if is_duplicate:
            print("[Lỗi] Mã sinh viên đã tồn tại trong hệ thống! Không thể thêm trùng.")
            continue
            
        input_name = input("Nhập họ và tên sinh viên: ").strip()
        student_name = " ".join(input_name.split()).title()
        
        toan_str = input("Nhập điểm môn Toán: ").strip()
        ly_str = input("Nhập điểm môn Lý: ").strip()
        hoa_str = input("Nhập điểm môn Hóa: ").strip()
        
 
        toan_clean = toan_str.replace(".", "", 1)
        ly_clean = ly_str.replace(".", "", 1)
        hoa_clean = hoa_str.replace(".", "", 1)
        
        if (not toan_clean.isdigit()) or (not ly_clean.isdigit()) or (not hoa_clean.isdigit()):
            print("[Lỗi] Điểm số phải là số và nằm trong khoảng từ 0 đến 10!")
            continue
            
        diem_toan = float(toan_str)
        diem_ly = float(ly_str)
        diem_hoa = float(hoa_str)
        
        if (diem_toan < 0 or diem_toan > 10) or (diem_ly < 0 or diem_ly > 10) or (diem_hoa < 0 or diem_hoa > 10):
            print("[Lỗi] Điểm số phải nằm trong khoảng từ 0 đến 10!")
            continue
 
        diem_tb = (diem_toan + diem_ly + diem_hoa) / 3
        
        if diem_tb < 5.0:
            xep_loai = "Yeu"
        elif diem_tb < 7.0:
            xep_loai = "TB"
        elif diem_tb < 8.0:
            xep_loai = "Kha"
        else:
            xep_loai = "Gioi"
            
        new_student = {
            "id": input_id,
            "ten": student_name,
            "diem_toan": diem_toan,
            "diem_ly": diem_ly,
            "diem_hoa": diem_hoa,
            "diem_tb": round(diem_tb, 2),
            "xep_loai": xep_loai
        }
        
        student_list = student_list + [new_student]
        print(f"Thêm thành công sinh viên {student_name} vào hệ thống!")
        
    elif choice == 3:

        if len(student_list) == 0:
            print("\nDanh sách trống, không có sinh viên để cập nhật!")
            continue
            
        search_id = input("Nhập mã SV cần sửa thông tin: ").strip().upper()
        
        is_found = False
        found_index = -1
        for i in range(len(student_list)):
            if student_list[i]["id"] == search_id:
                is_found = True
                found_index = i
                break
                
        if not is_found:
            print("[Thông báo] Không tìm thấy mã sinh viên cần sửa.")
        else:
            print(f"-> Đang sửa thông tin cho sinh viên: {student_list[found_index]['ten']}")
            new_name = input("Nhập tên mới (Bấm Enter để giữ nguyên): ").strip()
            toan_str = input("Nhập điểm Toán mới: ").strip()
            ly_str = input("Nhập điểm Lý mới: ").strip()
            hoa_str = input("Nhập điểm Hóa mới: ").strip()
            
            toan_clean = toan_str.replace(".", "", 1)
            ly_clean = ly_str.replace(".", "", 1)
            hoa_clean = hoa_str.replace(".", "", 1)
            
            if (not toan_clean.isdigit()) or (not ly_clean.isdigit()) or (not hoa_clean.isdigit()):
                print("[Lỗi] Điểm số nhập vào không hợp lệ! Hủy bỏ cập nhật.")
                continue
                
            diem_toan = float(toan_str)
            diem_ly = float(ly_str)
            diem_hoa = float(hoa_str)
            
            if (diem_toan < 0 or diem_toan > 10) or (diem_ly < 0 or diem_ly > 10) or (diem_hoa < 0 or diem_hoa > 10):
                print("[Lỗi] Điểm số phải nằm trong khoảng từ 0 đến 10! Hủy bỏ cập nhật.")
                continue
                
            if new_name != "":
                student_list[found_index]["ten"] = " ".join(new_name.split()).title()
                
            student_list[found_index]["diem_toan"] = diem_toan
            student_list[found_index]["diem_ly"] = diem_ly
            student_list[found_index]["diem_hoa"] = diem_hoa
            
            diem_tb = (diem_toan + diem_ly + diem_hoa) / 3
            student_list[found_index]["diem_tb"] = round(diem_tb, 2)
            
            if diem_tb < 5.0:
                student_list[found_index]["xep_loai"] = "Yeu"
            elif diem_tb < 7.0:
                student_list[found_index]["xep_loai"] = "TB"
            elif diem_tb < 8.0:
                student_list[found_index]["xep_loai"] = "Kha"
            else:
                student_list[found_index]["xep_loai"] = "Gioi"
                
            print("Cập nhật thông tin và tính lại xếp loại học lực thành công!")
            
    elif choice == 4:
        if len(student_list) == 0:
            print("\nDanh sách trống, không có dữ liệu để xóa!")
            continue
            
        delete_id = input("Nhập mã SV muốn xóa: ").strip().upper()
        
        is_found = False
        found_index = -1
        for i in range(len(student_list)):
            if student_list[i]["id"] == delete_id:
                is_found = True
                found_index = i
                break
                
        if not is_found:
            print("[Thông báo] Không tìm thấy mã sinh viên cần xóa.")
        else:
            confirm = input(f"Bạn có chắc chắn muốn xóa sinh viên '{student_list[found_index]['ten']}' không? (Y/N): ").strip().upper()
            if confirm == "Y":
                updated_list = []
                for i in range(len(student_list)):
                    if i != found_index:
                        updated_list = updated_list + [student_list[i]]
                student_list = updated_list
                print("Đã xóa sinh viên ra khỏi danh sách thành công.")
            else:
                print("Hủy bỏ thao tác xóa.")
                
    elif choice == 5:
        if len(student_list) == 0:
            print("\nDanh sách trống, không có dữ liệu để tìm kiếm!")
            continue
            
        keyword = input("Nhập Mã SV hoặc Tên sinh viên cần tìm: ").strip().lower()
        print("\n--- KẾT QUẢ TÌM KIẾM ---")
        match_count = 0
        
        for sv in student_list:
            if (keyword in sv["id"].lower()) or (keyword in sv["ten"].lower()):
                match_count = match_count + 1
                print(f"[{match_count}] Mã SV: {sv['id']} | Tên: {sv['ten']} | Điểm TB: {sv['diem_tb']:.2f} | Học lực: {sv['xep_loai']}")
                
        if match_count == 0:
            print("Không tìm thấy sinh viên nào trùng khớp với từ khóa.")
            
    elif choice == 6:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể sắp xếp!")
            continue
            
        print("1. Sắp xếp theo Điểm TB giảm dần")
        print("2. Sắp xếp theo Tên tăng dần từ A-Z")
        sort_type = input("Nhập lựa chọn sắp xếp (1-2): ").strip()
        
        n = len(student_list)
        if sort_type == "1":
            for i in range(n):
                for j in range(0, n-i-1):
                    if student_list[j]["diem_tb"] < student_list[j+1]["diem_tb"]:
                        temp = student_list[j]
                        student_list[j] = student_list[j+1]
                        student_list[j+1] = temp
            print("Đã sắp xếp danh sách theo điểm trung bình giảm dần thành công. Chọn Chức năng 1 để xem bảng.")
        elif sort_type == "2":
            for i in range(n):
                for j in range(0, n-i-1):
                    if student_list[j]["ten"] > student_list[j+1]["ten"]:
                        temp = student_list[j]
                        student_list[j] = student_list[j+1]
                        student_list[j+1] = temp
            print("Đã sắp xếp danh sách theo tên tăng dần từ A-Z thành công. Chọn Chức năng 1 để xem bảng.")
        else:
            print("Lựa chọn kiểu sắp xếp không hợp lệ!")
            
    elif choice == 7:
        gioi_count = 0
        kha_count = 0
        tb_count = 0
        yeu_count = 0
        
        for sv in student_list:
            if sv["xep_loai"] == "Gioi":
                gioi_count = gioi_count + 1
            elif sv["xep_loai"] == "Kha":
                kha_count = kha_count + 1
            elif sv["xep_loai"] == "TB":
                tb_count = tb_count + 1
            elif sv["xep_loai"] == "Yeu":
                yeu_count = yeu_count + 1
                
        print("\n--- THỐNG KÊ HỌC LỰC CỦA TOÀN BỘ DANH SÁCH ---")
        print(f"- Số lượng sinh viên Giỏi : {gioi_count}")
        print(f"- Số lượng sinh viên Khá  : {kha_count}")
        print(f"- Số lượng sinh viên TB   : {tb_count}")
        print(f"- Số lượng sinh viên Yếu  : {yeu_count}")
        print(f"Tổng số sinh viên trong hệ thống: {len(student_list)}")
        
    elif choice == 8:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể thống kê!")
            continue
            
        max_tb = student_list[0]["diem_tb"]
        min_tb = student_list[0]["diem_tb"]
        
        for sv in student_list:
            if sv["diem_tb"] > max_tb:
                max_tb = sv["diem_tb"]
            if sv["diem_tb"] < min_tb:
                min_tb = sv["diem_tb"]
                
        print("\n--- SINH VIÊN CÓ ĐIỂM SỐ NỔI BẬT ---")
        print(f"* Danh sách sinh viên có điểm trung bình CAO NHẤT ({max_tb:.2f}):")
        for sv in student_list:
            if sv["diem_tb"] == max_tb:
                print(f"  - Mã SV: {sv['id']} | Họ và tên: {sv['ten']}")
                
        print(f"\n* Danh sách sinh viên có điểm trung bình THẤP NHẤT ({min_tb:.2f}):")
        for sv in student_list:
            if sv["diem_tb"] == min_tb:
                print(f"  - Mã SV: {sv['id']} | Họ và tên: {sv['ten']}")
                
    elif choice == 9:
        if len(student_list) == 0:
            print("\nDanh sách trống, không thể phân loại!")
            continue
            
        print("\n--- BÁO CÁO PHÂN LOẠI HỌC LỰC CHI TIẾT ---")
        for index, sv in enumerate(student_list, start=1):
            print(f"{index}. Sinh viên: {sv['ten']} | Mã SV: {sv['id']} -> Điểm TB: {sv['diem_tb']:.2f} -> Xếp loại học lực: {sv['xep_loai']}")
            
    elif choice == 10:
        print("\nĐã lưu lại toàn bộ trạng thái dữ liệu. Chương trình kết thúc.")
        break