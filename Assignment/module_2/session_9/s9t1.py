menu = [
    ("Veg Burger", 60.0, True),
    ("Cold Coffee", 50.0, True),
    ("Chicken Sandwich", 90.0, False),
    ("Masala Dosa", 70.0, True),
    ("Veg Momos", 80.0, True),
    ("Egg Roll", 65.0, False),
    ("French Fries", 55.0, True),
    ("Paneer Wrap", 100.0, True),
]

process_item = lambda item: (item[0].upper(), round(item[1] * 1.05, 2))

gst_menu = list(map(process_item, menu))

print("--- Canteen Menu with 5% GST ---")
for entry in gst_menu:
  print(f"Item: {entry[0]} | Price with GST: ₹{entry[1]}")