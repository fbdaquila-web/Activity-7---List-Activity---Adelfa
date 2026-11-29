orders = []
for i in range(1,6):
    orders.append(input(f"Enter Order {i}: "))
original_orders = orders.copy()
print("Original Orders:\n",original_orders)
orders.append(input("Enter Additional Order: "))
print("Updated Orders:\n", orders)
priority_order = input("Enter Priority Order: ")
orders.insert(0, priority_order)
print("Updated Orders:\n", orders)

search_order = input("Search for an order: ")
if search_order in orders:
    print(f"Number of Occurrences: {orders.count(search_order)}")
    print(f"First Index: {orders.index(search_order)}")
else:
    print("Order not found.")

cancel = input("Enter order to cancel: ")
if cancel in orders:
    orders.remove(cancel)
print(f"Updated Orders:\n", orders)

removed_order = orders.pop()
print("Last Order Removed:", removed_order)

orders.sort()

print(f"===== FINAL ORDER REPORT =====\nOrders: {orders}\nTotal Remaining Orders: {len(orders)}")