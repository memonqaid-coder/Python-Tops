from s12t1_1 import stock

hardware_inventory = {}

stock.add_item(hardware_inventory, "Hammer", 12, 250.0)
stock.add_item(hardware_inventory, "Screwdriver Set", 3, 450.0)
stock.add_item(hardware_inventory, "Measuring Tape", 15, 120.0)
stock.add_item(hardware_inventory, "Pliers", 4, 180.0)
stock.add_item(hardware_inventory, "Safety Goggles", 2, 200.0)
stock.add_item(hardware_inventory, "Box of Nails", 50, 90.0)

low_items = stock.low_stock(hardware_inventory)

print("--- Hardware Shop Inventory System ---")
print(f"Low Stock Items (qty <= 5): {low_items}")