# print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")
# # Vòng lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
# for employee_number in range(1, 4):
# # Khởi tạo chiếc hộp dựng tổng tiền
# total_budget = 0
# print ("Đang xử lý nhan vien số", employee_number)
# # Nhập mức Lương
# salary = int(input(" Nhập mức Lương (VNĐ): "))
# # Thuc hiện thao tác cong dồn tiền vào chiếc hộp
# total_budget = total_budget + salary
# # Sau khi nhập xong ca 3 người, in tong tiền ra màn hình
# print ("-> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUAN BỊ LÀ:", total_budget, "VNĐ")

'''
Phân Tích Lỗi
1. Dò luồng thực thi (Trace Code) lý giải nguyên nhân
Vòng lặp lần 1 (Nhân viên 1): 
 * Hệ thống chạy vào vòng lặp.
 Dòng lệnh total_budget = 0 (hoặc total_budget = salary) được thực thi ngay bên trong vòng lặp.
 Nhập salary = 5.000.000. Biến total_budget lúc này bằng 5.000.000.
Vòng lặp lần 2 (Nhân viên 2):
 * Vòng lặp lặp lại lần thứ hai. Do câu lệnh khởi tạo nằm bên trong vòng lặp, biến total_budget bị reset (xóa sạch dữ liệu cũ) hoặc bị ghi đè trực tiếp.
 Nhập salary = 4.000.000. Biến total_budget lúc này bị ghi đè thành 4.000.000 (mất hoàn toàn 5.000.000 trước đó).
Vòng lặp lần 3 (Nhân viên 3):
 * Tiếp tục lặp lại và reset/ghi đè một lần nữa.
 Nhập salary = 6.000.000. Biến total_budget giữ giá trị 6.000.000.
Kết thúc vòng lặp:
 Chương trình in ra giá trị cuối cùng đang lưu trong bộ nhớ của total_budget là 6.000.000 VNĐ.

2. Lỗi logic kinh điển là gì?
 Lỗi vị trí khởi tạo biến (Variable Scope & Initialization): 
 Biến dùng để cộng dồn (total_budget) đáng lẽ phải được đặt bên ngoài (trước khi vào) vòng lặp. 
 Vì đặt bên trong vòng lặp, cứ mỗi lần có nhân viên mới, chiếc "hộp chứa tiền" lại bị đổ rỗng hoàn toàn và chỉ giữ lại số tiền của người cuối cùng.
'''

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")
# SỬA : Khởi tạo biến total_budget BÊN NGOÀI vòng lặp.
# Điều này giúp biến không bị reset (về 0) sau mỗi lần lặp.
total_budget = 0 
num_of_employees = 3 

# Sử dụng vòng lặp để duyệt qua từng nhân viên
for i in range(1, num_of_employees + 1):
    print(f"\nĐang xử lý nhân viên số {i}")
    
    salary = int(input("Nhập mức lương (VNĐ): "))
    
    total_budget += salary

print("-" * 40)
print(f"==> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget:,} VNĐ")