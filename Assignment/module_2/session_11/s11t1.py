import math


def main():
  print("--- Tiffin Delivery Desk ---")
  x = int(input("Enter x coordinate (0 to 20): "))
  y = int(input("Enter y coordinate (0 to 20): "))

  distance = math.sqrt(x**2 + y**2)
  rounded_distance = round(distance, 1)

  print(f"Distance: {rounded_distance} km")

  if rounded_distance <= 5.0:
    print("Free delivery")


if __name__ == "__main__":
  main()