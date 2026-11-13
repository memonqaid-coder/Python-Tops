def add_flat(register, wing, flat, owner, due):
  if wing not in register:
    register[wing] = {}
  register[wing][flat] = {"owner": owner, "due": due}


def record_payment(register, wing, flat, month, amount):
  if wing in register and flat in register[wing]:
    flat_dict = register[wing][flat]
    if "payments" not in flat_dict:
      flat_dict["payments"] = {}
    flat_dict["payments"][month] = amount
    print(f"Payment of ₹{amount} for {month} recorded for Wing {wing}, Flat {flat}.")
  else:
    print("Flat not found")


def main():
  print("--- Housing Society Register System ---")
  register = {}

  add_flat(register, "A", "101", "Aarav Sharma", 1500)
  add_flat(register, "A", "102", "Diya Patel", 0)
  add_flat(register, "B", "101", "Ananya Roy", 500)

  print("\n--- Recording Payments ---")
  record_payment(register, "A", "101", "January", 1500)
  record_payment(register, "A", "101", "February", 1500)
  record_payment(register, "A", "102", "January", 1000)
  record_payment(register, "B", "101", "January", 500)
  record_payment(register, "X", "999", "January", 2000)

  print("\n--- Final Society Register ---")
  for wing_name, flats in register.items():
    print(f"Wing: {wing_name}")
    for flat_num, details in flats.items():
      print(f"  Flat {flat_num} -> Owner: {details['owner']}, Due: ₹{details['due']}")
      if "payments" in details:
        print(f"    Payments: {details['payments']}")


if __name__ == "__main__":
  main()