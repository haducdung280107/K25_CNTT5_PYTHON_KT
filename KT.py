cau_thu=[]
def display_menu():
    print("1.Hiện thị danh sách cầu thủ")
    print("2.Tiếp nhận cầu thủ mới")
    print("3.Cập nhật cầu thủ mới")
    print("4.Xoá cầu thủ (Thanh lý hộp đồng)")
    print("5.Tìm kiếm cầu thủ")
    print("6 Thống kê phân loại phong độ")
    print("7.Đánh giá phong độ tự động")
    print("8.thoát chương trình")
def hieu_suat(ĐHS):
        if ĐHS<15:
            return "Cần thanh lý / Cho mượn"
        elif ĐHS>=15 and ĐHS<30:
            return "Dự bị chiến lược"
        elif ĐHS>=30 and ĐHS<50:
            return "Trụ cột đội bóng"
        else:
            return "Ngôi sao đẳng cấp"
def hienthidanhsach():
    if len(cau_thu)==0:
        print("danh sách hiện chưa có cầu thủ")
    else:
        for index,item in enumerate(cau_thu,start=1):
            print(f"{index} | Mã:{item["id"]} | Tên:{item["name"]} | Số Trận:{item["tran_dau"]} | Bàn Thắng:{item["ban_thang"]} | Kiến Tạo:{item["kien_tao"]} | Hiệu suất:{item["ĐHS"]} | Phong độ:{item["rank"]} ")
def dieukiennhapid(cau_thu_list,cau_thu_id):
    for index,item in enumerate( cau_thu_list):
        if (cau_thu_id==item["id"]):
            return index
        return -1
def themcauthu(cau_thu_list):
        new_id=input("Mời nhập id cầu thủ :").strip().upper()
        index= dieukiennhapid(cau_thu_list,new_id)
        if index ==-1:
            print("Mã cầu thủ đã tồn tại")
        if index!=-1:
            while True:
                new_name=input("Mời nhập tên cầu thủ : ").strip()
                if len(new_name)==0:
                    print("Tên cầu thủ không được để trống")
                else:
                    break
            while True:
                new_tran_dau=int(input("mời nhập số trận đấu: "))
                if new_tran_dau<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            while True:
                new_ban_thang=int(input("mời nhập số bàn thắng: "))
                if new_ban_thang<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            while True:
                new_kien_tao=int(input("mời nhập số kiến tạo: "))
                if new_kien_tao<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            dhs = new_tran_dau*1 + new_ban_thang*3 + new_kien_tao*2
            phong_do = hieu_suat(dhs)
            new_cau_thu={
                "id":new_id,
                "name":new_name,
                "tran_dau":new_tran_dau,
                "ban_thang":new_ban_thang,
                "kien_tao":new_kien_tao,
                "ĐHS":dhs,
                "rank":phong_do
            }
            cau_thu.append(new_cau_thu)
            print("Thêm cầu thủ thành công")
def capnhatcauthu(cau_thu_list):
        update_id=input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()
        index= dieukiennhapid(cau_thu_list,update_id)
        if index !=-1:
            while True:
                update_tran_dau=int(input("mời nhập số trận đấu: "))
                if update_tran_dau<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            while True:
                update_ban_thang=int(input("mời nhập số bàn thắng: "))
                if update_ban_thang<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            while True:
                update_kien_tao=int(input("mời nhập số kiến tạo: "))
                if update_kien_tao<0 :
                    print("Vui lòng nhập số dương")
                else:
                    break
            update_dhs = update_tran_dau*1 + update_ban_thang*3 + update_kien_tao*2
            update_phong_do = hieu_suat(update_dhs)
            for item in cau_thu_list:
                item["tran_dau"]=update_tran_dau
                item["ban_thang"]=update_ban_thang
                item["kien_tao"]=update_kien_tao
                item["ĐHS"]=update_dhs
                item["rank"]=update_phong_do
            print("Cập nhật thành công")
        else:
            print("Không tìm thấy cầu thủ")
def xoacauthu(cau_thu_list):
    delete_id=input("Nhập mã cầu thủ muốn xoá: ")
    index=dieukiennhapid(cau_thu_list,delete_id)
    if index!=-1:
        sure=input("Bạn có chắc muốn xoá câu thủ không(Có/Không):")
        if sure=="Có":
            for item in cau_thu_list:
                cau_thu.remove(item)
                print(f"Đã xoá thành công cầu thủ mã {delete_id}")
                return 
        if sure=="Không":
            print("Đã huỷ chức năng")
            return
    else:
        print("Không tìm thấy cầu thủ")
def timkiemcauthu(cau_thu_list):
    print("1. Tìm chính xác theo mã cầu thủ")
    print("2. Tìm gần đúng theo tên cầu thủ")
    try:
        sub_choice = int(input("Mời nhập lựa chọn tìm kiếm (1 hoặc 2): "))
    except ValueError:
        print("Lựa chọn không hợp lệ!")
        return
    results = []
    if sub_choice == 1:
        search_id = input("Nhập mã cầu thủ cần tìm: ").strip().upper()
        for item in cau_thu_list:
            if item["id"] == search_id:
                results.append(item)
                break
    elif sub_choice == 2:
        search_name = input("Nhập tên sinh viên cần tìm: ").strip().lower()
        for item in cau_thu_list:
            if search_name in item["name"].lower():
                results.append(item)
    else:
        print("Lựa chọn không hợp lệ!")
        return
while True:
    display_menu()
    try:
        choice=int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue
    match choice:
        case 1:
            hienthidanhsach()
        case 2:
            themcauthu(cau_thu)
        case 3:
            capnhatcauthu(cau_thu)
        case 4:
            xoacauthu(cau_thu)
        case 5:
            timkiemcauthu(cau_thu)
        case 8:
            print("thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")