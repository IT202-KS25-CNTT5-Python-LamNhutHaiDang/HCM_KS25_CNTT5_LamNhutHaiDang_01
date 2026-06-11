def show_product(products: list):
    if len(products) == 0:
        print("Chưa có sản phẩm trong kho!\n")
        return
    title =f"{'id':<10}|{'name':<30}|{'price (VND)':<15}|{'stock':<10}|{'safe':<10}|{'sum_price (VND)':<20}|{'status':<10}"
    header = "Sản phẩm trong kho hàng"
    print("=" * len(title))
    print(header.center(len(title)))
    print("=" * len(title))
    print(title)
    for item in products:
        print(f"{item['id']:<10}|{item['name']:<30}|{item['price']:<15}|{item['stock']:<10}|{item['safe']:<10}|{item['sum_price']:<20}|{item['status']:<10}")
    print("=" * len(title))

def find_id(item, products):
    check = False
    for index,i in enumerate(products):
        if item == i['id']:
            check = index
    return check

def add_product(products: list):
    while True:
        id_product = input("Nhập vào mã sản phẩm: ")
        if not id_product:
            print("Vui lòng không để trống!\n")
            continue
        check = find_id(id_product, products)
        if check:
            print("Mã sản phẩm đã có trong kho!\n")
            continue
        break
    while True:
        name_product = input("Nhập vào tên sản phẩm: ")
        if not name_product:
            print("Vui lòng không để trống!\n")
            continue
        break
    while True:
        price_product = input("Nhập vào đơn giá sản phẩm: ")
        if not price_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            price_product = int(price_product)
            if price_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    while True:
        stock_product = input("Nhập vào số lượng tồn đầu kỳ của sản phẩm: ")
        if not stock_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            stock_product = int(stock_product)
            if stock_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    while True:
        safe_product = input("Nhập vào định mức tối thiểu của sản phẩm: ")
        if not safe_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            safe_product = int(safe_product)
            if safe_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    sum_prices = price_product * stock_product
    if stock_product == 0:
        status_product = "Hết hàng"
    elif stock_product > safe_product:
        status_product = "Cảnh báo"
    elif stock_product <= (safe_product * 3):
        status_product = "An toàn"
    else:
        status_product = "Quá tải"
        
    product = {
        'id': id_product,
        'name': name_product,
        'price': price_product,
        'stock': stock_product,
        'safe': safe_product,
        'sum_price': sum_prices,
        'status': status_product
    }
    products.append(product)
    print("Đã thêm thành công!\n")
    
def update_product(products):
    while True:
        id_product = input("Nhập vào mã sản phẩm cần cập nhật: ")
        if not id_product:
            print("Vui lòng không để trống!\n")
            continue
        check = find_id(id_product, products)
        if not check:
            print("Mã sản phẩm chưa có trong kho!\n")
            continue
        break
    while True:
        price_product = input("Nhập vào đơn giá sản phẩm: ")
        if not price_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            price_product = int(price_product)
            if price_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    while True:
        stock_product = input("Nhập vào số lượng tồn đầu kỳ của sản phẩm: ")
        if not stock_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            stock_product = int(stock_product)
            if stock_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    while True:
        safe_product = input("Nhập vào định mức tối thiểu của sản phẩm: ")
        if not safe_product:
            print("Vui lòng không để trống!\n")
            continue
        try:
            safe_product = int(safe_product)
            if safe_product < 0:
                print("Vui lòng nhập số lớn hơn 0!\n")
                continue
            break
        except ValueError:
            print("Vui lòng nhập số!\n")
    sum_prices = price_product * stock_product
    if stock_product == 0:
        status_product = "Hết hàng"
    elif stock_product > safe_product:
        status_product = "Cảnh báo"
    elif stock_product <= (safe_product * 3):
        status_product = "An toàn"
    else:
        status_product = "Quá tải"
    # products['price'][]
    print("Đã sửa thành công!\n")
    

def remove_product():
    pass

def find_product():
    pass

def manage_product():
    pass

def classify_status():
    pass

def show_menu():
    header = "QUẢN LÝ CỬA HÀNG"
    print("=" * (len(header) + 20))
    print(header.center(len(header) + 20))
    print("=" * (len(header) + 20))
    print("""1. Hiển thị danh sách kho hàng
2. Khai báo sản phẩm mới
3. Cập nhật số lượng và giá vốn
4. Xóa sản phẩm khỏi danh mục
5. Tìm kiêm sản phẩm
6. Thống kê trạng thái kho hàng
7. Phân loại trạng thái tự động
8. Thoát chương trình""")
    print("=" * (len(header) + 20))
    
def main():
    products = [
        {
            'id': "SP001",
            'name': 'Chuot khong day Logitech',
            'price': 250000,
            'stock': 15,
            'safe': 20,
            'sum_price': 3750000,
            'status': 'Cảnh báo'
            }]
    while True:
        show_menu()
        choice = input("Nhập vào lựa chọn của bạn: ")
        if not choice:
            print("Vui lòng không để trông!\n")
        try:
             choice = int(choice)
        except ValueError:
            print("Vui lòng nhập số!\n")
        match choice:
            case 1:
                show_product(products)
            case 2:
                add_product(products)
            case 3:
                update_product(products)
            case 4:
                pass
            case 5:
                pass
            case 6:
                pass
            case 7:
                pass
            case 8:
                print("Thoát chương trình!")
                break 
            case _:
                print("Lựa chọn không phù hợp!\n") 

main()