from s12t3_1 import (
    add_item,
    cart_total,
    gst_amount,
    low_stock,
    shop_name,
)

inventory = {}

add_item(inventory, "Hammer", 12, 250.0)
add_item(inventory, "Screwdriver Set", 3, 450.0)
add_item(inventory, "Measuring Tape", 15, 120.0)
add_item(inventory, "Pliers", 4, 180.0)
add_item(inventory, "Safety Goggles", 2, 200.0)
add_item(inventory, "Box of Nails", 50, 90.0)

print(f"=== Welcome to {shop_name} ===")

cart_valid = {"Hammer": 2, "Measuring Tape": 3}

print("\n--- Testing Cart 1 (All items valid) ---")
total_1 = cart_total(inventory, cart_valid)
print(f"Cart 1 Total: ₹{total_1}")

cart_mixed = {"Screwdriver Set": 1, "Paint Brush": 4}

print("\n--- Testing Cart 2 (Contains missing item) ---")
total_2 = cart_total(inventory, cart_mixed)
print(f"Cart 2 Total: ₹{total_2}")