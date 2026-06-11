def menu():
    print("=" * 50)
    print(
        "1. Hiển thị danh sách khách hàng\n" \
        "2. Đăng ký khách hàng mới\n" \
        "3. Cập nhật thông tin giao dịch\n" \
        "4. Xóa dữ liệu khách hàng\n" \
        "5. Tìm kiếm khách hàng\n" \
        "6. Thống kê phân hạng thành viên\n" \
        "7. Phân hạng khách hàng tự động\n" \
        "8. Thoát chương trình"
    )
    print("=" * 50)

def validate(prompt, style="str"):
    while True:
        val = input(prompt)
        if val == "":
            print("Không được để trống")
            continue
        if style == "int":
            try:
                n = int(val)
                if n < 0:
                    print("Chỉ được nhập số nguyên dương")
                    continue
                return n
            except:
                print("Nhập sai")
        return val

def show_list(customer):
    if not customer:
        print("Danh sách trống")
        return
    print(f"{'ID':<10} | {'Họ tên':<20} | {'Số điện thoại':<10} | {'Tổng chi tiêu':<10} | {'Số lần mua':<10} | {'Tỷ lệ chiết khấu':<10} | {'Hạng thành viên':<10}")
    for i in customer:
        print(f"{i['ID']:<10} | {i['Họ tên']:<20} | {i['Số điện thoại']:<13} | {i.get('Tổng chi tiêu'):<13} | {i.get('Số lần mua'):<10} | {i.get('Tỷ lệ chiết khấu'):<16} | {i.get('Hạng thành viên'):<16}")

def add_new(customer):
    id_in = validate("Nhập ID khách hàng: ")
    for i in customer:
        if i['ID'] == id_in:
            print("ID đã tồn tại")
            return
    name = validate("Nhập tên khách hàng: ")
    phone = validate("Nhập số điện thoại khách hàng: ")
    customer.append({"ID": id_in, "Họ tên": name, "Số điện thoại": phone, "Tổng chi tiêu ban đầu" :0, "Số lần mua ban đầu" :0})
    print("Đã thêm thành công")

def member(total_spend):
    if total_spend < 5000000:
        return "Đồng", 0
    elif total_spend < 15000000:
        return "Bạc", 2
    elif total_spend < 30000000:
        return "Vàng", 5
    else:
        return "Kim cương", 10

def update_info(customer):
    id_up = input("Nhập ID khách hàng cần cập nhật: ")
    for i in customer:
        if i['ID'] == id_up:
            total = validate("Nhập tổng chi tiêu: ", "int")
            rank, discount = member(total)
            i['Tổng chi tiêu'] = total
            i['Hạng thành viên'] = rank
            i['Tỉ lệ chiết khấu'] = discount
            print("Đã cập nhật!")
            return
    print("Không tìm được khách àng")

# def remove_cus(customer):
#     id_remove = input("Nhập ID khách hàng cần xóa: ")
#     for i in customer:
#         if i['ID'] == id_remove:

def main():
    customer = [
        {"ID" :"KH001", "Họ tên" :"Tran Minh Cuong", "Số điện thoại" : "0987654321", "Tổng chi tiêu" :12500000 , "Số lần mua" :5 , "Tỷ lệ chiết khấu" :"5%", "Hạng thành viên" :"Vàng" }
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn (1-8): ")
        match choice:
            case "1":
                show_list(customer)
            case "2":
                add_new(customer)
            case "3":
                update_info(customer)
            case "4":
                print()
            case "5":
                print()
            case "6":
                print()
            case "7":
                print()
            case "8":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

main()

