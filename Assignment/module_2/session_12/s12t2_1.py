def gst_amount(price, rate=18):
  return price * (rate / 100)


def cart_total(inventory, cart):
  total = 0.0
  for name, qty in cart.items():
    if name in inventory:
      item_price = inventory[name]["price"]
      item_total = (item_price + gst_amount(item_price)) * qty
      total += item_total
    else:
      print(f"Notice: Item '{name}' is missing from inventory and was skipped.")
  return round(total, 2)