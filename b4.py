ma_benh_nhan = input("Nhập mã bệnh nhân: ")

nhiet_do_str = input("Nhập nhiệt độ cơ thể: ")
nhip_tim_str = input("Nhập nhịp tim: ")

nhiet_do = float(nhiet_do_str)
nhip_tim = int(nhip_tim_str)

print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")

print(f"Mã bệnh nhân: {ma_benh_nhan}")

print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(nhiet_do))

print(f"Nhịp tim: {nhip_tim} nhịp/phút")
print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(nhip_tim))

print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")