# Nên ép kiểu khi nhập hoặc hiển thị để có thể chuyển từ str về float 
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")

patient_name = str(input("Nhập tên bệnh nhân: "))
weight = float(input("Nhập cân nặng bệnh nhân: "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")

print(f"Bệnh nhân: {patient_name}")

print(f"Cân nặng đã nhập: {weight}")

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là: ",type(weight))


