inventory_stock = 100
total_revenue = 0.0

while True:
    print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
    print("1. Nhập thêm hàng vào kho")
    print("2. Bán hàng")
    print("3. Xem báo cáo tổng quan")
    print("4. Thoát chương trình")
    print("=================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print("\n NHẬP HÀNG")

        try:
            amount = int(input("Nhập số lượng muốn thêm: "))

            if amount < 0:
                print("Dữ liệu nhập phải lớn hơn 0")
            else:
                inventory_stock += amount
                print(f"Nhập thành công {amount} sản phẩm")
                print(f"Tồn kho hiện tại: {inventory_stock}")
        except ValueError:
            print("Vui lòng nhập số hợp lệ")

    if choice == "2":
        print("\n BÁN HÀNG")

        try: 
            quantity = int(input("Nhập số lượng mua: "))
            price = float(input("Nhập đơn giá: "))

            if quantity <= 0 or price <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0")
            
            elif quantity > inventory_stock:
                print(f" Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}")

            else:
                subtotal = quantity * price

                discount = 0
                if subtotal >= 1000:
                    discount = subtotal * 0.1

                after_discount = subtotal - discount
                vat = after_discount * 0.08
                final_total = after_discount + vat

                inventory_stock -= quantity
                total_revenue += final_total

                print("-> Hóa đơn chi tiết:")
                print(f"Số lượng: {quantity} | Đơn giá: ${price}")
                print(f"Tạm tính: ${subtotal}")
                print(f"Giảm giá (10%): ${discount}")
                print(f"Thuế VAT (8%): ${vat}")
                print(f"Tổng thanh toán: ${final_total}")
                print("Đã bán thành công!")
        except ValueError:
            print("Vui lòng nhập số hợp lệ")

    elif choice == "3":
        print("\n--- BÁO CÁO KINH DOANH ---")
        print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
        print(f"Tổng doanh thu: ${total_revenue}")

    elif choice == "4":
        print("Đang lưu dữ liệu...")
        print("Thoát chương trình thành công!")
        break


    else:
        print("Lựa chọn ko hợp lệ")




            