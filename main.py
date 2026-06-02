delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED" 
delivery_orders.remove("GE003-CANCEL") 

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

# phân tích lỗi 

# insert(0, "GE000") & Vị trí "GE002": Lệnh này chèn "GE000" vào đầu danh sách, 
# đẩy tất cả phần tử cũ sang phải, khiến "GE002" chuyển từ index 1 sang index 2. 
# Do đó, lệnh delivery_orders[1] = "GE002-UPDATED" đã sửa sai vị trí của "GE001" thay vì "GE002".

# Lỗi remove(3) & Phương thức remove(): remove() xóa theo giá trị chứ không phải vị trí; 
# dòng code lỗi vì tìm giá trị 3 không có trong danh sách. Để xóa "GE003-CANCEL", 
# cần viết: delivery_orders.remove("GE003-CANCEL").

# Phương thức pop() & Biến transferred_order: pop() xóa và trả về phần tử cuối danh sách; 
# chương trình lỗi vì gọi pop() nhưng không gán kết quả vào biến transferred_order. Để lưu lại, 
# cần viết: transferred_order = delivery_orders.pop().