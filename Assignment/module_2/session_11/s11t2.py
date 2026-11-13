import math


def main():
  print("--- Tiffin Delivery Desk ---")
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

  print(f"Bags needed: {bags}")
  print(f"Free tiffins earned: {free_tiffins}")
  print(f"Delivery charge: ₹{delivery_charge}")


if __name__ == "__main__":
  main()