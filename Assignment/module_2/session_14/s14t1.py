def add_flat(register, wing, flat, owner, due):
  if wing not in register:
    register[wing] = {}
  register[wing][flat] = {"owner": owner, "due": due}


def main():
  print("--- Housing Society Register System ---")
  register = {}

  while True:
    wing = input("Enter wing (or 'done' to finish): ").strip()
    if wing.lower() == "done":
      break

    flat = input("Enter flat number: ").strip()
    owner = input("Enter owner name: ").strip()
    due = float(input("Enter maintenance due (₹): "))

    add_flat(register, wing, flat, owner, due)
    print(f"Flat {flat} ({wing}) added successfully.\n")

  print("\n--- Final Society Register ---")
  for wing_name, flats in register.items():
    print(f"Wing: {wing_name}")
    for flat_num, details in flats.items():
      print(f"  Flat {flat_num} -> Owner: {details['owner']}, Due: ₹{details['due']}")


if __name__ == "__main__":
  main()