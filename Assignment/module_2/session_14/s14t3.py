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


def generate_report(register):
  print("\n--- Society Financial Report ---")
  society_outstanding = 0.0

  for wing_name, flats in register.items():
    wing_total_due = 0.0
    wing_total_paid = 0.0

    print(f"\nWing: {wing_name}")
    print("-" * 40)

    for flat_num, details in flats.items():
      owner = details["owner"]
      due = details["due"]
      wing_total_due += due

      paid = 0.0
      if "payments" in details:
        paid = sum(details["payments"].values())
      wing_total_paid += paid

      print(f"  Flat {flat_num} ({owner}) -> Due: ₹{due}, Paid: ₹{paid}")

    wing_outstanding = wing_total_due - wing_total_paid
    society_outstanding += wing_outstanding

    print("-" * 40)
    print(f"Wing {wing_name} Summary:")
    print(f"  Total Dues: ₹{wing_total_due}")
    print(f"  Total Paid: ₹{wing_total_paid}")
    print(f"  Outstanding Amount: ₹{wing_outstanding}")

  print("=" * 40)
  print(f"Total Outstanding Amount for Whole Society: ₹{society_outstanding}")
  print("=" * 40)


def main():
  print("--- Housing Society Register System ---")
  register = {}

  add_flat(register, "A", "101", "Aarav Sharma", 1500)
  add_flat(register, "A", "102", "Diya Patel", 1000)
  add_flat(register, "A", "201", "Kabir Mehta", 2500)
  add_flat(register, "B", "101", "Ananya Roy", 500)
  add_flat(register, "B", "102", "Rohan Verma", 1200)
  add_flat(register, "B", "201", "Meera Joshi", 800)

  print("\n--- Recording Payments ---")
  record_payment(register, "A", "101", "January", 1500)
  record_payment(register, "A", "101", "February", 1500)
  record_payment(register, "A", "102", "January", 1000)
  record_payment(register, "B", "101", "January", 500)
  record_payment(register, "X", "999", "January", 2000)

  generate_report(register)


if __name__ == "__main__":
  main()