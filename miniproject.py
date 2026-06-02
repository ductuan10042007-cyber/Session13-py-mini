cars = []
next_id = 1


def nhap_khong_rong(thong_bao):
    while True:
        data = input(thong_bao).strip()

        if data == "":
            print("Không được để trống!")
        else:
            return data


def them_xe():
    global next_id

    print("\n===== THÊM XE MỚI =====")

    loai_xe = nhap_khong_rong("Nhập loại xe: ")
    chu_xe = nhap_khong_rong("Nhập tên chủ xe: ")

    xe = {
        "id": next_id,
        "type": loai_xe,
        "owner": chu_xe
    }

    cars.append(xe)

    print("Đã thêm xe thành công!")

    next_id += 1


def hien_thi_danh_sach():
    print("\n===== DANH SÁCH XE =====")

    if len(cars) == 0:
        print("Bãi xe hiện đang trống!")
        return

    print(f"{'ID':<5}{'LOẠI XE':<20}{'CHỦ XE'}")

    for xe in cars:
        print(f"{xe['id']:<5}{xe['type']:<20}{xe['owner']}")


def tim_kiem_xe():
    print("\n===== TÌM KIẾM XE =====")

    id_tim = input("Nhập ID cần tìm: ")

    if id_tim.isdigit() == False:
        print("ID phải là số!")
        return

    id_tim = int(id_tim)

    for xe in cars:
        if xe["id"] == id_tim:
            print("Thông tin xe:")
            print(xe)
            return

    print(f"Không tìm thấy xe có ID {id_tim}!")


def xoa_xe():
    print("\n===== XÓA XE =====")

    id_xoa = input("Nhập ID cần xóa: ")

    if id_xoa.isdigit() == False:
        print("ID phải là số!")
        return

    id_xoa = int(id_xoa)

    for xe in cars:
        if xe["id"] == id_xoa:
            cars.remove(xe)

            print(f"Đã xóa xe ID {id_xoa} thành công!")
            return

    print("Không tìm thấy xe để xóa!")


while True:

    print("\n========== QUẢN LÝ BÃI XE ==========")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe")
    print("3. Tìm kiếm xe theo ID")
    print("4. Xóa xe khỏi bãi")
    print("5. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn: ")

    if lua_chon == "1":
        them_xe()

    elif lua_chon == "2":
        hien_thi_danh_sach()

    elif lua_chon == "3":
        tim_kiem_xe()

    elif lua_chon == "4":
        xoa_xe()

    elif lua_chon == "5":
        print("Đã thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ!")