product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    choice = (input("""===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình
        Moi ban nhap vao lua chon: """))
    if not choice.isdigit():
        print ("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue 
    match choice:
        case "1":
            print("Danh sách sản phẩm hiện tại:")
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for index , product in enumerate(product_list, start=1):
                    if product["quantity"] == 0:
                        status = ("Hết hàng")
                    elif product["quantity"] <= 5:
                        status = ("Sắp hết hàng.")
                    else:
                        status = ("Còn hàng.")

                    print(f"{index}. "
                          f"Mã SP: {product['product_id']} |"
                          f"Tên: {product['product_name']} |"
                          f"Giá: {product['price']} |"
                          f"Tồn kho: {product['quantity']} |"
                          f"Đã bán: {product['sold']} |"
                          f"Đổi trả: {product['returned']} |"
                          f"Giảm giá: {product['discount']}% |"
                          f"Trạng thái: {status}")

        case "2":
            id_product = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            product_sell = None
            for product in product_list:
                if product["product_id"] == id_product:
                    product_sell = product
                    break
            if product_sell is None:
                print("Không tìm thấy mã sản phẩm.")
                continue

            quantity_input = input("Nhập số lượng khách muốn mua: ")
            if not quantity_input.isdigit() or int(quantity_input) <= 0:
                print("Số lượng phải là một số nguyên dương!")
                continue
            sell_quantity = int(quantity_input)
            if sell_quantity > product_sell["quantity"]:
                print("Số lượng khách muốn mua vượt quá số lượng tồn kho!")
                continue
            product_sell["quantity"] -= sell_quantity
            product_sell["sold"] += sell_quantity
            sale_price = product_sell["price"] * (100 - product_sell["discount"]) / 100
            total_price = sale_price * sell_quantity
            print(f"tổng số tiền khách phải trả: {total_price} VNĐ")
        case "3":
            is_found = None
            target_product_id = input("Nhập mã sản phẩm khách muốn đổi/trả:").strip().upper()

            for target_product in product_list:
                if target_product["product_id"] == target_product_id:
                    is_found = target_product
                    break

                if is_found is None:
                        print("Không tìm thấy mã SP.")
                        continue

                return_quantity = input("Nhập số lượng đổi/trả: ")

                if return_quantity.isdigit() or int(return_quantity) <= 0:
                    print("Số lượng phải là 1 số nguyên dương!")
                
                if return_quantity > is_found['sold']:
                    print("Số lượng sản phẩm đổi/trả vượt quá số lượng tồn kho!")

                is_found['sold'] -= return_quantity
                is_found['quantity'] += return_quantity
                is_found['returned'] += return_quantity

                discount_price = target_product['price'] * (100 - target_product['discount']) / 100
                refund = discount_price * return_quantity
                print(f"Số tiền hoàn lại cho khách: {refund} VNĐ.")
        case "4":
            sale_productid = input("Nhập mã sản phẩm muốn áp dụng giảm giá: ").strip().upper()
            product_discount = None
            for product in product_list:
                if product["product_id"] == sale_productid:
                    product_discount = product
                    break
            if product_discount is None:
                print("Không tìm thấy mã sản phẩm.")
                continue
            percent_discount = input("Nhập phần trăm giảm giá (0-70): ")
            if not percent_discount.isdigit() or int(percent_discount) < 0 or int(percent_discount) > 70:
                print("Phần trăm giảm giá phải là một số nguyên từ 0 đến 70!")
                continue
            product_discount["discount"] = int(percent_discount)
            print("Giảm giá đã được áp dụng.")
        case "5":
            add_productid = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            product_add = None
            for product in product_list:
                if product["product_id"] == add_productid:
                    product_add = product
                    break
            if product_add is None:
                print("Không tìm thấy mã sản phẩm.")
                continue
            add_quantity = input("Nhập số lượng cần nhập thêm: ")
            if not add_quantity.isdigit() or int(add_quantity) <= 0:
                print("Số lượng phải là một số nguyên dương!")
                continue
            product_add["quantity"] += int(add_quantity)
            print("Số lượng đã được cập nhật.")
        case "6":
            print("đã thóat chương trình.")