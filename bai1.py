cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("=========================================================")
    print("             SHOPEE CART MANAGEMENT SYSTEM               ")
    print("=========================================================")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("=========================================================")
    choice = input("Mời bạn chọn chức năng (1-5): ")

    if choice == "1":
        print("--- CHI TIẾT GIỎ HÀNG ---")
        print("STT | Mã SP | Tên Sản Phẩm                | SL | Đơn Giá       | Thành Tiền")
        print("-------------------------------------------------------------------------")
        for idx, item in enumerate(cart_items):
            print(f"{idx + 1:<2} | {item['id']:<4} | {item['name']:<28} | {item['number']:<2} | {item['price']:,}đ | {item['number'] * item['price']:,}đ")
        print("-------------------------------------------------------------------------")
        total_price = sum([item['price'] * item['number'] for item in cart_items])
        total_number = sum([item['number'] for item in cart_items])
        print(f"=> Tổng số lượng sản phẩm trong giỏ: {total_number}")
        print(f"=> TỔNG TIỀN THANH TOÁN {total_price:,}đ")
    elif choice == "2":
        new_id = input("Nhập mã sản phẩm:")
        prod_name = input("Nhập tên sản phẩm:")
        prod_stock = int(input("Nhập số lượng:"))
        prod_price = int(input("Nhập đơn giá:"))

        new_item = {
            "id": new_id,
            "name": prod_name,
            "number": prod_stock,
            "price": prod_price
        }
        cart_items.append(new_item)
        print("Đã thêm sản phẩm vào giỏ hàng")
        
    elif choice == "3":
        target_prod_id = input("Nhập mã sản phẩm: ")
        for item in cart_items:
            if item["id"] == target_prod_id:
                new_stock = int(input("Nhập số lượng mới: "))
                item["number"] = new_stock
                print("Đã cập nhật số lượng")
                break
        else:
            print("Không tìm thấy sản phẩm!")   
    elif choice == "4":
        target_prod_id = input("Nhập mã sản phẩm: ")
        for item in cart_items:
            if item['id'] == target_prod_id:
                cart_items.remove(item)
                print("Đã xóa sản phẩm khỏi giỏ hàng")
                break
        else:
            print("Không tìm thấy sản phẩm!")   
    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ!")