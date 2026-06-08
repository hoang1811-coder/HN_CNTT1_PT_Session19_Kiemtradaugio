products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products(products_list):
    if len(products_list) == 0 :
        print("Cửa hàng hiện không có sản phẩm nào")
        return
    print("Danh sách sản phẩm \n ")
    for item in products_list:
        print(f"ID: {item['id']} | Tên sản phẩm : {item['name']} | Giá bán : {item['price']}")
    print("-----------------------------")

def add_product(products_list):
    print("\n Thêm sản phẩm")
    while True :
        new_product_id = input("Mời bạn nhập ID của sản phẩm mới :").strip()
        if new_product_id == "" :
            print("ID của sản phẩm không được để trống !")
        else :
            break
    
    while True :
        new_product_name = input("Mời bạn nhập tên của sản phẩm mới :").strip()
        if new_product_name == "" :
            print("Tên sản phẩm không được để trống !")
        else :
            break

    while True :
        try :
            new_product_price = int(input("Mời bạn nhập giá của sản phẩm mới :"))
            if new_product_price <= 0 :
                print("Giá bán phải lớn hơn 0 ")
            else :
                break
        except ValueError :
            print("Giá bán phải là số nguyên")
    new_product = {
        'id' : new_product_id,
        'name' : new_product_name,
        'price':new_product_price,
    }
    products_list.append(new_product)
    print("Thêm sản phẩm mới thành công!!!")

def update_price(products_list) :
    print("Cập nhật giá sản phẩm \n")
    products_id = input("Mời bạn nhập id cần thay đổi giá :").strip().upper()
    for item in products_list:
        if item['id'] == products_id:
            while True :
                try :
                    products_price = int(input("Mời bạn nhập giá mới cập nhật :"))
                    if products_price <= 0 :
                        print("Giá phải lớn hơn 0")
                    else :
                        break
                except ValueError :
                    print("Giá phải là số nguyên")
            item['price'] = products_price
            print("Cập nhật giá thành công !")
            return
    print(f"Không tìm thấy ID : {products_id} trong giỏ hàng")

while True :
    print()
    print(""" 
            ---- QUẢN LÝ CỬA HÀNG - MINI STORE -----
          1.Xem danh sách sản phẩm hiện có
          2.Thêm mới một sản phẩm
          3.Cập nhật giá sản phẩm theo ID
          4.Thoát chương trình

          """)
    choice = input("Mời nhập lựa chọn của bạn :")
    if choice == "1" :
        show_products(products)
    elif choice == "2":
        add_product(products)
    elif choice == "3" :
        update_price(products)
    elif choice == "4" :
        print("Cảm ơn bạn đã sử dụng chương trình!")
        break
    else :
        print("Lựa chọn không hợp lệ , vui lòng chọn lại !")
