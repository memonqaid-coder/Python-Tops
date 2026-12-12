# shop_app.py
from hardware_shop import new_bill_number
import hardware_shop.pricing as pricing
from hardware_shop.stock import OutOfStockError, check_stock, reduce_stock


def process_customer_bill(customer_name, item, pieces_needed, pieces_per_box):
  print(f"\n--- Customer: {customer_name} ---")
  boxes = pricing.boxes_needed(pieces_needed, pieces_per_box)

  try:
    item_info = check_stock(item)
    price_per_box = item_info["price"]
    reduce_stock(item, boxes)

    bill_no = new_bill_number()
    subtotal = boxes * price_per_box
    gst = pricing.gst_amount(subtotal)
    raw_total = subtotal + gst
    final_total = pricing.round_down_to_five(raw_total)

    print(f"Bill Number: {bill_no}")
    print(f"Item: {item} | Boxes: {boxes} @ ₹{price_per_box}/box")
    print(f"Subtotal: ₹{subtotal:g} | GST (18%): ₹{gst:g}")
    print(f"Total (rounded down to 5): ₹{final_total:g}")
  except OutOfStockError as err:
    print(f"Order Failed for {customer_name}: {err}")


def main():
  orders = [
      (
          "Aarav Sharma",
          "hex_bolts",
          120,
          50,
      ),  # 3 boxes @ ₹450 = 1350 + 243 GST = 1593 -> ₹1590
      (
          "Meera Joshi",
          "drill_bits",
          500,
          10,
      ),  # 50 boxes requested > 25 available -> OutOfStockError
      (
          "Rohan Desai",
          "door_hinges",
          45,
          20,
      ),  # 3 boxes @ ₹600 = 1800 + 324 GST = 2124 -> ₹2120
  ]

  idx = 0
  while idx < len(orders):
    customer_name, item, pieces_needed, pieces_per_box = orders[idx]
    process_customer_bill(customer_name, item, pieces_needed, pieces_per_box)
    idx += 1


if __name__ == "__main__":
  main()