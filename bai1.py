# append() thêm GE004 vào cuối list
# insert(0,...) chèn GE000 vào đầu nên các phần tử phía sau tăng index
# Sau khi chèn, GE002 nằm ở index 2 nên cần cập nhật delivery_orders[2]
# remove() xóa theo giá trị nên phải truyền "GE003-CANCEL"
# pop() lấy và xóa phần tử cuối, cần lưu vào biến transferred_order


# danh sách đơn hàng
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
# thêm cuối danh sách
delivery_orders.append("GE004")
# chèn đầu danh sách
delivery_orders.insert(0, "GE000")
# cập nhật mã đơn hàng GE002
delivery_orders[2] = "GE002-UPDATED"
# xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")
# lấy đơn hàng cuối cùng ra để bàn giao
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)