# trace code nhập nhân viên số 2 có số ngày công là 0
# hệ thống vẫn chạy vì đang được coi là trong cùng 1 điều kiện 
# lỗi ở việc có 2 trường hợp nhưng không dùng else
# code

print("====hệ thống gửi email thưởng tết")

for employee_number in range(1,4):
    print("đang xử lý nhân viên số ",employee_number)
    working_days=int(input('nhpaj số ngày công trong thnags'))
    if(working_days>0):
        bonus_amount=working_days*200000
        print("đã gửi email: chúc mừng nhận được ",bonus_amount,"vnd tiền thưởng")
    else :
        print('Cảnh báo : nhân virn nghỉ cả tháng .không xét duyệt thưởng')