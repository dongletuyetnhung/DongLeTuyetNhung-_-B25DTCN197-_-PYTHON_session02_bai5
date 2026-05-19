patient_name = input("họ và tên bệnh nhân: ")
patient_age = input("tuổi: ")
spO2_level = input("nồng độ oxy trong máu: ")
heart_rate = input("nhịp tim: ")
has_insurance = input("có thẻ bảo hiểm y tế không? (yes/no): ")

if spO2_level < 90 or heart_rate > 120 :
    status = "báo động đỏ"
elif (spO2_level >= 90 and spO2_level <= 95) or (heart_rate >= 100 and heart_rate <= 120 ) :
    status = "báo động vàng"
else :
    status = "báo động xanh"
    
if patient_age < 6 or patient_age >= 80 :
    print("có bảo hiểm y tế không (yes/no): ")
elif has_insurance == "yes" :
    price = 250000
else :
    price = 500000


print("\n --- Phiếu Khám Bệnh Điện Tử--- \n ")
print(f"Họ và tên : {patient_name}")
print(f"Tuổi : {patient_age}")
print(f"Nồng độ oxy trong máu : {spO2_level}")
print(f"Nhịp tim : {heart_rate}")
print(f"Thẻ bảo hiểm ý tế : {has_insurance}")
print(f"Phân luồng nổi bật : {status}")
print(f"Viện phí : {price}")

print("\n --- Log hệ thống --- \n")
print(f"patient_name : {type(patient_name)}")
print(f"patient_age : {type(patient_age)}")
print(f"spo2_level : {type(spO2_level)}")
print(f"heart_rate : {type(heart_rate)}")