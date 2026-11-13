from functools import reduce

menu = [
    ("Veg Burger", 60.0, True),
    ("Cold Coffee", 50.0, True),
    ("Chicken Sandwich", 90.0, False),
    ("Masala Dosa", 70.0, True),
    ("Veg Momos", 60.0, True),
    ("Egg Roll", 65.0, False),
    ("French Fries", 45.0, True),
    ("Paneer Wrap", 100.0, True),
]

process_item = lambda item: (item[0].upper(), round(item[1] * 1.05, 2))

gst_menu = list(map(process_item, menu))

print("--- Canteen Menu with 5% GST ---")
for entry in gst_menu:
  print(f"Item: {entry[0]} | Price with GST: ₹{entry[1]}")

is_budget_veg = lambda item: item[2] == True and item[1] <= 60

budget_veg_menu = list(filter(is_budget_veg, menu))

print("\n--- Budget Vegetarian Items (≤ ₹60) ---")
for entry in budget_veg_menu:
  print(f"Item: {entry[0]} | Price: ₹{entry[1]} | Veg: {entry[2]}")


calc_sum = lambda a, b: a + b
apply_discount = lambda total: total - 15 if total > 200 else total


def order_total(prices):
  if not prices:
    return 0.0
  subtotal = reduce(calc_sum, prices)
  final_amount = apply_discount(subtotal)
  return round(final_amount, 2)


print("\n--- Testing order_total() Function ---")
test_order_1 = [80, 100]
test_order_2 = [100, 100]
test_order_3 = [120, 140]

print(f"Order 1 [80, 100] (₹180): Final Bill = ₹{order_total(test_order_1)}")
print(f"Order 2 [100, 100] (₹200): Final Bill = ₹{order_total(test_order_2)}")
print(f"Order 3 [120, 140] (₹260): Final Bill = ₹{order_total(test_order_3)}")