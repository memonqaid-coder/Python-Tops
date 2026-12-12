# hardware_shop/stock.py


class OutOfStockError(Exception):
  pass


INVENTORY = {
    "hex_bolts": {"boxes": 40, "price": 450},
    "steel_nails": {"boxes": 65, "price": 220},
    "door_hinges": {"boxes": 30, "price": 600},
    "pvc_elbows": {"boxes": 50, "price": 320},
    "wall_plugs": {"boxes": 80, "price": 150},
    "drill_bits": {"boxes": 25, "price": 950},
    "wood_screws": {"boxes": 55, "price": 380},
    "cable_ties": {"boxes": 70, "price": 190},
}


def check_stock(item):
  key = item.strip().lower()
  if key not in INVENTORY:
    raise OutOfStockError(f"Unknown hardware item '{item}'.")
  return INVENTORY[key]


def reduce_stock(item, qty):
  key = item.strip().lower()
  if key not in INVENTORY:
    raise OutOfStockError(f"Unknown hardware item '{item}'.")

  boxes_to_remove = int(qty)
  if boxes_to_remove <= 0:
    raise ValueError("Quantity to reduce must be a positive integer.")

  available = INVENTORY[key]["boxes"]
  if boxes_to_remove > available:
    raise OutOfStockError(
        f"Insufficient stock for '{key}': requested {boxes_to_remove} boxes,"
        f" only {available} available."
    )

  INVENTORY[key]["boxes"] = available - boxes_to_remove
  return INVENTORY[key]["boxes"]