def add_item(inventory, name, qty, price):
  inventory[name] = {"qty": qty, "price": price}


def low_stock(inventory, limit=5):
  low_items = []
  for name, details in inventory.items():
    if details["qty"] <= limit:
      low_items.append(name)
  return low_items