product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 0
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    choice = input("Vui lòng chọn chức năng (1-5): ")
    if choice not in ['1', '2', '3', '4', '5']:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
        continue
    if choice == '1':
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm: ")
            for item in product_list:
                stock_warning = ("hết hàng" if item["quantity"]==0 else "sắp hết hàng "if item["quantity"]< 5 else "còn hàng ")
                print(f"MSP: {item['product_id']}, Tên sản phẩm: {item['product_name']}, Giá: {item['price']}, Số lượng: {item['quantity']}{stock_warning}")
    
    elif choice == '2':
        name_product_to_buy = input("Nhập mã sản phẩm khách hàng muốn mua: ")
        quantity_customer_buy = int(input("Nhập số lượng khách hàng muốn mua: "))
        name_product_to_buy = name_product_to_buy.strip().upper()
        for item in product_list:
            if item["product_id"]== name_product_to_buy :
                if item["quantity"] >= quantity_customer_buy:
                    item["quantity"] -= quantity_customer_buy
                    item["sold"]+= quantity_customer_buy
                    price_to_pay= item["price"] * quantity_customer_buy
                    print(f"Số tiền cần thanh toán: {price_to_pay}")
                    break
                else:
                    print(f"Số lượng sản phẩm {item['product_name']} không đủ để bán. Vui lòng nhập lại.")
                    break
        
        else:
            print("Mã sản phẩm không tồn tại. Vui lòng nhập lại.")
    elif choice == '3':
        id_product_to_import= input("Nhập mã sản phẩm cần nhập thêm: ")
        id_product_to_import = id_product_to_import.strip().upper()
        for item in product_list:
            if item["product_id"]== id_product_to_import:
                break
        else:
            print("Mã sản phẩm không tồn tại. Vui lòng nhập lại.")
            continue        
        quantity_to_import = int(input("Nhập số lượng cần nhập thêm: "))
        if quantity_to_import < 0:
            print("Số lượng nhập thêm phải là số dương. Vui lòng nhập lại.")
            continue
        item["quantity"] += quantity_to_import
        print(f"Số lượng sản phẩm {item['product_name']} đã được cập nhật.")
    elif choice == '4':
        total_revenue_shop =0
        print("\nBáo cáo doanh thu: ")
        for item in product_list:
            total_revenue = item["price"]* item["sold"]
            total_revenue_shop += total_revenue
            if total_revenue > 0:
                print(f"MSP: {item['product_id']}, Tên sản phẩm: {item['product_name']}, Doanh thu: {total_revenue}")
            else:
                print(f"MSP: {item['product_id']}, Tên sản phẩm: {item['product_name']}, Doanh thu: 0")
        print(f"Tổng doanh thu của cửa hàng: {total_revenue_shop}")
    elif choice == '5':
        print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
        break