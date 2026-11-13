menu = [
    ("Veg Burger", 60.0, True),  # Passes: Veg, price <= 60
    ("Cold Coffee", 50.0, True),  # Passes: Veg, price <= 60
    ("Chicken Sandwich", 90.0, False),  # Fails: Non-veg
    ("Masala Dosa", 70.0, True),  # Fails: Price > 60
    ("Veg Momos", 60.0, True),  # Passes: Veg, price <= 60
    ("Egg Roll", 65.0, False),  # Fails: Non-veg
    ("French Fries", 45.0, True),  # Passes: Veg, price <= 60
    ("Paneer Wrap", 100.0, True),  # Fails: Price > 60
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