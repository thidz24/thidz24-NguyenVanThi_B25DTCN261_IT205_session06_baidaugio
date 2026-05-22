# Người dùng nhập dữ liệu
price_product = int(input("Nhập đơn giá sản phẩm: "))
number_product = int(input("Nhập số lượng sản phẩm: "))

# Tổng tiền
total_price = price_product * number_product

# Logic khuyến mãi
if total_price  >= 1000000:
    discount_price = total_price - total_price * 0.1
else:
    discount_price = total_price

# In ra màn hình
print("Số tiền quý khách phải thanh toán là: VND",discount_price)

# Tạo biến đếm và mật khẩu đúng
password_right = int("123456")
count = 0

# Sử dụng vòng lặp để cho người dùng nhập lại
while count < 4:
    # cho người dùng nhập mật khẩu
    input_password = int(input("Nhập mật khẩu: "))
    # kiểm tra người dùng nhập
    if input_password == password_right:
        print("Đăng nhập thành công!")
        exit()
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        count += 1
    if count == 3:
        print("Tài khoản đã bị khóa")
        exit()
        
# Tạo biến để lưu trữ
total_product = 0
number_valid_package = int(input("Nhập số thùng hàng: "))
count_valid_package = 0
# sử dụng vòng lặp để người dùng nhập liên tục
for i in range (1,number_valid_package + 1):
    input_product = int(input("Nhập số lượng sản phẩm: "))
    if input_product < 0:
        print("Số lượng không hợp lệ!")
        continue
    elif input_product == 0:
        break
    else:
        total_product += input_product
        count_valid_package += 1

# In ra màn hình
print("Tổng số thùng hàng hợp lệ đã đếm: ",count_valid_package)
print("Tổng số lượng sản phẩm thu được: ",total_product)
