from s12t2_1 import pricing, stock

hardware_inventory = {}

stock.add_item(hardware_inventory, "Hammer", 12, 250.0)
stock.add_item(hardware_inventory, "Screwdriver Set", 3, 450.0)
stock.add_item(hardware_inventory, "Measuring Tape", 15, 120.0)
stock.add_item(hardware_inventory, "Pliers", 4, 180.0)
stock.add_item(hardware_inventory, "Safety Goggles", 2, 200.0)
stock.add_item(hardware_inventory, "Box of Nails", 50, 90.0)

customer_cart = {"Hammer": 2, "Screwdriver Set": 1, "Paint Brush": 5}

print("--- Hardware Shop Checkout ---")
total_bill = pricing.cart_total(hardware_inventory, customer_cart)
print(f"Final Cart Total (including GST): ₹{total_bill}")