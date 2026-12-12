import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PAYMENTS_FILE = os.path.join(BASE_DIR, "payments.txt")
SUMMARY_FILE = os.path.join(BASE_DIR, "summary.txt")


def add_flat(register, wing, flat, owner, due):
  if wing not in register:
    register[wing] = {}
  register[wing][flat] = {"owner": owner, "due": due}


def record_payment(register, wing, flat, month, amount, payments_file=PAYMENTS_FILE):
  amount = int(amount)
  if wing in register and flat in register[wing]:
    flat_dict = register[wing][flat]
    if "payments" not in flat_dict:
      flat_dict["payments"] = {}
    flat_dict["payments"][month] = flat_dict["payments"].get(month, 0) + amount

  r = open(payments_file, "r", encoding="utf-8")
  existing = r.read()
  r.close()
  prefix = "" if (not existing or existing.endswith("\n")) else "\n"

  f = open(payments_file, "a", encoding="utf-8")
  f.write(f"{prefix}{wing}|{flat}|{month}|{amount}\n")
  f.close()
  print(f"Recorded payment: {wing}-{flat} | {month} | ₹{amount}")


def add_payment_menu(register, payments_file=PAYMENTS_FILE):
  wing = input("Enter wing: ").strip()
  flat = input("Enter flat: ").strip()
  month = input("Enter month: ").strip()
  amount = int(input("Enter amount (₹): ").strip())
  record_payment(register, wing, flat, month, amount, payments_file)


def view_all(register, payments_file=PAYMENTS_FILE):
  f = open(payments_file, "r", encoding="utf-8")
  text = f.read()
  f.close()

  total = 0
  print(f"\n{'Flat':<10} {'Owner':<18} {'Month':<10} {'Amount (₹)':>12}")
  print("-" * 54)

  for line in text.split("\n"):
    cleaned = line.strip()
    if cleaned:
      parts = cleaned.split("|")
      if len(parts) == 4:
        wing = parts[0].strip()
        flat = parts[1].strip()
        month = parts[2].strip()
        amt = int(parts[3].strip())

        if wing in register and flat in register[wing]:
          owner = register[wing][flat]["owner"]
        else:
          owner = "Unknown"

        flat_label = f"{wing}-{flat}"
        total += amt
        print(f"{flat_label:<10} {owner:<18} {month:<10} {amt:>12}")

  print("-" * 54)
  print(f"Total collected: ₹{total}")


def write_summary(payments_file=PAYMENTS_FILE, out_file=SUMMARY_FILE):
  month_totals = {}

  f = open(payments_file, "r", encoding="utf-8")
  text = f.read()
  f.close()

  for line in text.split("\n"):
    cleaned = line.strip()
    if cleaned:
      parts = cleaned.split("|")
      if len(parts) == 4:
        month = parts[2].strip()
        amt = int(parts[3].strip())
        if month not in month_totals:
          month_totals[month] = 0
        month_totals[month] += amt

  out = open(out_file, "w", encoding="utf-8")
  for month, total in month_totals.items():
    out.write(f"{month}: ₹{total}\n")
  out.close()
  print(f"Summary written to {out_file}")


def seed_register():
  register = {}
  add_flat(register, "A", "101", "Aarav Sharma", 1500)
  add_flat(register, "A", "102", "Diya Patel", 1000)
  add_flat(register, "A", "201", "Kabir Mehta", 2500)
  add_flat(register, "B", "101", "Ananya Roy", 500)
  add_flat(register, "B", "102", "Rohan Verma", 1200)
  add_flat(register, "B", "201", "Meera Joshi", 800)
  return register


def main():
  register = seed_register()

  while True:
    print("\n--- Society Register Menu ---")
    print("1 Add payment")
    print("2 View all")
    print("3 Write summary")
    print("4 Exit")

    choice = input("Choose an option (1-4): ").strip()
    if choice == "1":
      add_payment_menu(register)
    elif choice == "2":
      view_all(register)
    elif choice == "3":
      write_summary()
    elif choice == "4":
      print("Exiting...")
      break
    else:
      print("Invalid choice. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
  main()