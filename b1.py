# Các biến cục bộ : bao gồm inventory_stock , total_revenue , biến theo luồng hoạt động của funtion là amount 
# Thêmm sản phẩm vào trong kho hàng , khởi tạo hàm , cho người dùng nhập vào số sản phẩm cần thêm , sau đó tăng số lượng sản phẩm trong kho lên 
# Bán hàng : Yêu cầu người dùng nhập vào số lượng cần mua , kiểm tra xem số lượng cần mua có <= số lượng tồn kho hay không , nếu có cho người dùng mua và tính tiến 
#  Tính tổng tiền tạm tính = quantity * price.
# - Nếu tổng tiền >= 1000, giảm giá 10% (Tạo biến cục bộ discount trong hàm).
# - Cộng thêm 8% thuế VAT vào tổng tiền sau giảm giá.
# - Return giá trị tổng tiền cuối cùng.
# Sau đó in ra thông tin đơn hàng .
# Chức năng 3 : in ra báo cáo , in ra toàn bộ tổng doanh thu và số lượng tồn kho 
inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    return inventory_stock
def calculate_final_price(quantity, price):
    total_money = quantity * price 
    if total_money >= 1000:
        discount = total_money*0.1
        total_money = total_money - discount
    else:
        discount = 0
    total_money += total_money*0.08
    return total_money,discount


def process_sale(quantity, final_total):
    global inventory_stock , total_revenue
    if quantity > inventory_stock:
        return False
    total_revenue += final_total
    return total_revenue
    
def print_report():
    """
    Hàm thực hiện chức năng báo cáo trạng thái tồn kho và doanh thu đạt được
    trả về danh sách tồn kho và doanh thu
    """
    print("--- BÁO CÁO DOANH THU ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

while True:
    print ("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================

""")
    choice = input("Chọn chức năng (1-4): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ,vui lòng chọn lại.")
        continue
    choice = int(choice)
    match choice:
        case 1:
            amount = input("Nhập số lượng cần thêm: ")
            if not amount.isdigit():
                print("Số lượng không hợp lệ")
                continue
            amount = int(amount)
            add_stock(amount)
            print(f"Đã nhập thành công {amount} sản phẩm.")
            print(f"Tồn khi hiện tại: {inventory_stock}")
        case 2:
            quantity = input("Nhạp số lượng mua: ")
            if not quantity.isdigit():
                print("Số lượng không hợp lệ.")
                continue
            quantity = int(quantity)
            if quantity < 0:
                print("Số lượng sản phẩm không được âm")
                continue
            price = input("Nhập đơn giá ($): ")
            if not price.isdigit():
                print("Đơn giá không hợp lệ")
                continue
            price = int(price)
            if price < 0:
                print("Đơn giá không được âm")
                continue
            final_total,discount = calculate_final_price(quantity, price)
            report_final = process_sale(quantity, final_total)
            if not report_final:
                print(f"[Lỗi]: không đủ số lượng hàng , tồn kho chỉ còn {inventory_stock}")
                continue
            print("-> Hóa đơn chi tiết: ")
            print(f"Số lượng: {quantity} | Đơn giá: ${price}")
            print(f"Số tiền ban đầu: ${quantity*price}")
            print(f"Giảm giá (10%): ${discount}")
            print(f"Thuế VAT (8%): ${quantity*price*0.08}")
            print(f"Tổng thanh toán: ${final_total}")
            print("Đã thanh toán thành công!")
        case 3:
            print_report()
        case 4:
            print("Đã thoát chương trình")
            break
        case _:
            print("Lựa chọn không phù hợp , vui lòng nhập lại.")