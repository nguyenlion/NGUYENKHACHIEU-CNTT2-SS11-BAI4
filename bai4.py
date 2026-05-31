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
        "sold": 7
    }
]

while True:
    print("""
    ===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
    1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
    2. Bán sản phẩm cho khách hàng
    3. Nhập thêm hàng vào kho
    4. Xem báo cáo doanh thu
    5. Thoát chương trình
    """)

    choice = int(input("Mời bạn nhập lựa chọn (1-5): "))

    # Kiểm tra bẫy số 5: nằm ngoài phạm vi từ 1 đến 5
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 5:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
            
        case 1:
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("\nDanh sách sản phẩm hiện tại:")
                for index, product in enumerate(product_list, start=1):
                    # Tính toán trạng thái dựa theo số lượng tồn kho
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {status}")      
                    
        case 2:
            print("\n--- BÁN SẢN PHẨM ---")

            search_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            # Tìm kiếm sản phẩm
            target_product = None
            for product in product_list:
                if search_id == product["product_id"]:
                    target_product = product
                    break
            
            # Kiểm tra sản phẩm có tồn tại không
            if target_product is None:
                print("Không tìm thấy sản phẩm cần bán")
            else:
                print(f"Sản phẩm: {target_product['product_name']} (Tồn kho: {target_product['quantity']})")
                
                # Nhập và kiểm tra số lượng mua hợp lệ
                buy_quantity = int(input("Nhập số lượng khách mua: "))
                if buy_quantity <= 0:
                    print("Số lượng mua không hợp lệ")
                # Kiểm tra số lượng vượt quá tồn kho
                elif buy_quantity > target_product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                else:
                    # Thỏa mãn mọi điều kiện thì tiến hành bán hàng
                    target_product["quantity"] -= buy_quantity  # Trừ tồn kho
                    target_product["sold"] += buy_quantity      # Tăng đã bán
                    total_pay = buy_quantity * target_product["price"]
                    
                    print(f"Bán hàng thành công!")
                    print(f"Số tiền khách cần thanh toán: {total_pay} VND")

        case 3:
            print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")

            search_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            # Tìm kiếm sản phẩm
            target_product = None
            for product in product_list:
                if search_id == product["product_id"]:
                    target_product = product
                    break
            
            # Kiểm tra sản phẩm có tồn tại không
            if target_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho")
            else:
                print(f"Sản phẩm: {target_product['product_name']} (Tồn kho hiện tại: {target_product['quantity']})")
                
                # Nhập và kiểm tra số lượng nhập hợp lệ
                import_quantity = int(input("Nhập số lượng nhập thêm: "))
                if import_quantity <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                else:
                    # Thỏa mãn mọi điều kiện sẽ cộng thêm vào kho
                    target_product["quantity"] += import_quantity
                    print(f"Đã nhập kho thành công! Tồn kho mới: {target_product['quantity']}")

        case 4:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            
            total_store_revenue = 0
            best_sold_quantity = -1
            best_product_name = ""
            has_sales = False
            
            # tính toán
            for index, product in enumerate(product_list, start=1):
                # Tính doanh thu từng sản phẩm
                product_revenue = product["price"] * product["sold"]
                total_store_revenue += product_revenue
                
                # Kiểm tra xem thực sự có phát sinh bán hàng không
                if product["sold"] > 0:
                    has_sales = True
                
                # In
                print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}")
                
                # Tìm sản phẩm bán chạy nhất 
                if product["sold"] > best_sold_quantity:
                    best_sold_quantity = product["sold"]
                    best_product_name = product["product_name"]
            
            print("")
            
            # Kiểm tra xem toàn bộ cửa hàng đã bán được cái nào chưa
            if not has_sales:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"Tổng doanh thu: {total_store_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_product_name}")

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")