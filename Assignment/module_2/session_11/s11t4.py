import math
import random


def main():
  print("--- Tiffin Delivery Desk ---")

  for i in range(1, 4):
    print(f"\n--- Order {i} of 3 ---")

    order_id_num = random.randint(1000, 9999)
    order_id = f"TF-{order_id_num}"
    print(f"Order ID: {order_id}")

    x = int(input("Enter x coordinate (0 to 20): "))
    y = int(input("Enter y coordinate (0 to 20): "))

    distance = math.sqrt(x**2 + y**2)
    rounded_distance = round(distance, 1)

    print(f"Distance: {rounded_distance} km")

    is_free_delivery = rounded_distance <= 5.0
    if is_free_delivery:
      print("Free delivery")

    tiffins = int(input("Enter number of tiffins (1 to 40): "))

    bags = math.ceil(tiffins / 4)

    free_tiffins = math.floor(tiffins / 5)

    if is_free_delivery:
      delivery_charge = 0
    else:
      delivery_charge = math.ceil(distance) * 10

    lucky_val = random.random()
    rounded_lucky = round(lucky_val, 2)
    discount_applied = lucky_val < 0.2

    paid_tiffins = tiffins - free_tiffins
    tiffin_cost = paid_tiffins * 70
    discount_amount = 50 if discount_applied else 0
    total_bill = tiffin_cost + delivery_charge - discount_amount
    if total_bill < 0:
      total_bill = 0

    print(f"Bags needed: {bags}")
    print(f"Free tiffins earned: {free_tiffins}")
    print(f"Delivery charge: ₹{delivery_charge}")
    print(f"Lucky draw value: {rounded_lucky}")
    if discount_applied:
      print("Lucky draw discount applied: ₹50 off!")
    else:
      print("Lucky draw discount applied: No")
    print(f"Total Bill: ₹{total_bill}")


if __name__ == "__main__":
  main()