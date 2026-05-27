total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu:"))
reduced_amount = 0

# Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn (số nguyên)
total_invoice = int(input('Nhập tổng tiền hóa đơn ban đầu: '))
# Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền
if total_invoice >= 500000 :
    total_invoice *= 0.9

print('---HÓA ĐƠN THANH TOÁN RIKKEI STORE---')
print('Tổng tiền hóa đơn ban đầu:', total_amount, 'VND')