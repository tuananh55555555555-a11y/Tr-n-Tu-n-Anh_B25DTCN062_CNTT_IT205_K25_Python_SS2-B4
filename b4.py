age = int(input("Nhập tuổi của bệnh nhân: "))
Systolic_Blood_Pressure = int(input("Nhập huyết áp tâm thu của bệnh nhân: "))
blood_sugar = int(input("Nhập đường huyết của bệnh nhân: "))

if age < 0 or Systolic_Blood_Pressure < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else: 
    if age < 75 and (90 <= Systolic_Blood_Pressure <= 150) and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
