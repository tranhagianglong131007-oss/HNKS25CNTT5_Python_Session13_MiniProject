car_list = []
next_id = 1

while True:
    print(""" 
    QUẢN LÝ BÃI XE - SMART PARKING

    1. Check-in (Đăng ký xe vào)
    2. Báo cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình
""")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except:
        print("Vui lòng nhập số nguyên (1-5)")
        continue

    match choice:
        case 1: 
            while True:
                plate = input("Nhập vào biển số xe: ").strip().upper()
                if plate == "":
                    print("Biển số không được để trống, hãy nhập lại!")
                    continue
                break

            flag = False
            for car in car_list:
                if car["plate"] == plate:
                    flag = True
                    break
            if flag:
                print("ERR-01: Xe với biển số này đã tồn tại trong bãi!")
                continue

            while True:
                try:
                    type_car = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                    if type_car == 1 or type_car == 2:
                        break
                    else:
                        print("Loại xe không phù hợp, vui lòng nhập lại")
                except:
                    print("ERR-02: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")

            while True:
                try:
                    hours = int(input("Nhập giờ xe vào (0-24): "))
                    if hours < 0 or hours > 24:
                        print("Giờ không hợp lệ, hãy nhập lại!")
                        continue
                    break
                except:
                    print("Giờ nhập phải là số nguyên!")

            car = {
                "id": next_id,
                "plate": plate,
                "type_car": type_car,
                "entry_hour": hours
            }
            car_list.append(car)
            next_id += 1
            print(" Xe đã được check-in thành công!")

        case 2:
            if len(car_list) == 0:
                print("Bãi xe hiện đang trống !")
            else:
                print("ID |  Biển số xe | Loại xe  | Giờ vào")
                
                for car in car_list:
                    if car["type_car"] == 1:
                        type_name = "Xe máy"
                    else:
                        type_name = "Ô tô"
                    print(f"{car["id"]} | {car["plate"]} | {type_name} | {car["entry_hour"]}")
        
        case 3:
            while True:
                find_plate = input("Nhập biển số xe cần tìm: ").strip().upper()
                if find_plate == "":
                    print("Dữ liệu không được để trống, hãy nhập lại!")
                    continue
                break

            found = False
            for car in car_list:
                if car["plate"] == find_plate:
                    print(f"Thông tin chi tiết: ID: {car["id"]} | Biển số: {car["plate"]} | Loại xe: {car["type"]} | Giờ vào: {car["entry_time"]}")
                    found = True
                    break
            if not found:
                print(f"Không tìm thấy biển số {find_plate} trong hệ thống!")                
        
        case 4:
                   
            plate = input("Nhập biển số xe ra: ").strip().upper()
            found = None
            for car in car_list:
                if car["plate"] == plate:
                    found = car
                    break
            if found is None:
                print("ERR-04: Không tìm thấy xe!")
                continue

            try:
                exit_hour = int(input("Nhập giờ xe ra (0-23): "))
                if exit_hour < 0 or exit_hour > 23:
                    print("Giờ không hợp lệ!")
                    continue
            except:
                print("Giờ nhập phải là số nguyên!")
                continue

            if exit_hour < found["entry_hour"]:
                print("ERR-05: Giờ ra không hợp lệ (nhỏ hơn giờ vào)!")
                continue

            duration = exit_hour - found["entry_hour"]
            if duration == 0:
                duration = 1  

            fee = duration * (5000 if found["type_car"] == 1 else 20000)
            print(f"Xe {plate} đã check-out. Phí: {fee} VND")

            car_list.remove(found)
            
        case 5:  
            print(" Thoát chương trình. Hẹn gặp lại!")
            break

        case _: 
            print("Vui lòng nhập lựa chọn hợp lệ!")
