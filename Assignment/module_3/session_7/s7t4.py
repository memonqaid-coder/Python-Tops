# fest_passes.py


class FestPass:
  def __init__(self, holder):
    self.holder = holder.strip()

  def price(self):
    return 500

  def perks(self):
    return "General fest entry and access to main stage shows."

  def group_price(self, count=1, discount_percent=0):
    subtotal = self.price() * count
    return subtotal * (1 - discount_percent / 100)


class StudentPass(FestPass):
  def price(self):
    return 300

  def perks(self):
    return "Student entry, daytime workshops, and club stalls."


class AlumniPass(FestPass):
  def price(self):
    return 800

  def perks(self):
    return "Alumni entry, reserved seating, and alumni lounge access."


class VIPPass(FestPass):
  def price(self):
    return 2000

  def perks(self):
    return (
        "All-access entry, front-row seating, backstage pass, and complimentary"
        " meal."
    )


PASS_CLASSES = {
    "G": FestPass,
    "S": StudentPass,
    "A": AlumniPass,
    "V": VIPPass,
}


def print_receipt(pass_obj):
  pass_price = pass_obj.price()
  pass_perks = pass_obj.perks()
  print(
      f"Holder: {pass_obj.holder} | Price: ₹{pass_price} | Perks: {pass_perks}"
  )


def register_pass(registrations, preset=None):
  if preset is not None:
    raw_holder, raw_code, raw_count, raw_discount = preset
    print(f"Enter holder name: {raw_holder}")
    print(f"Enter pass type (G/S/A/V): {raw_code}")
    print(f"Enter pass count: {raw_count}")
    print(f"Enter discount percent: {raw_discount}")
  else:
    raw_holder = input("Enter holder name: ").strip()
    raw_code = input("Enter pass type (G/S/A/V): ").strip().upper()
    raw_count = input("Enter pass count: ").strip()
    raw_discount = input("Enter discount percent: ").strip()

  code = raw_code.strip().upper()
  if code not in PASS_CLASSES:
    print(f"Invalid pass type '{raw_code}'. Choose G, S, A, or V.")
    return

  try:
    count = int(raw_count)
    discount = float(raw_discount)
  except ValueError:
    print("Count must be an integer and discount must be a number.")
    return

  if count < 1:
    print("Count must be at least 1.")
    return
  if discount < 0 or discount > 100:
    print("Discount percent must be between 0 and 100.")
    return

  pass_cls = PASS_CLASSES[code]
  pass_obj = pass_cls(raw_holder)
  amount = pass_obj.group_price(count, discount)
  registrations.append((code, pass_obj, count, discount, amount))
  print(
      f"Registered {type(pass_obj).__name__} x{count} ({discount:g}% off) for"
      f" {pass_obj.holder}: ₹{amount:g}"
  )


def print_totals(registrations):
  per_type_totals = {
      "G": 0.0,
      "S": 0.0,
      "A": 0.0,
      "V": 0.0,
  }
  grand_total = 0.0

  idx = 0
  while idx < len(registrations):
    code, _, _, _, amount = registrations[idx]
    per_type_totals[code] += amount
    grand_total += amount
    idx += 1

  print("\n--- Fest Pass Totals ---")
  for code, cls in PASS_CLASSES.items():
    print(f"{code} ({cls.__name__}): ₹{per_type_totals[code]:g}")
  print(f"Grand Total: ₹{grand_total:g}")


def registration_menu(presets=None):
  registrations = []
  step = 0

  while True:
    print("\n--- Fest Pass Registration Menu ---")
    print("1. Register pass")
    print("2. View totals")
    print("3. Exit")

    if presets is not None:
      if step < len(presets):
        item = presets[step]
        step += 1
        choice = item[0]
      else:
        choice = "3"
      print(f"Choose an option (1-3): {choice}")
    else:
      choice = input("Choose an option (1-3): ").strip()

    if choice == "1":
      preset_data = item[1] if presets is not None else None
      register_pass(registrations, preset=preset_data)
    elif choice == "2":
      print_totals(registrations)
    elif choice == "3":
      print_totals(registrations)
      print("Exiting...")
      break
    else:
      print("Invalid option. Choose 1, 2, or 3.")


def main():
  test_presets = [
      ("1", ("Aarav Sharma", "S", "4", "10")),  # 300 * 4 * (1 - 0.10) = 1080
      ("1", ("Meera Joshi", "A", "2", "0")),  # 800 * 2 * (1 - 0.00) = 1600
      ("1", ("Rohan Desai", "V", "1", "0")),  # 2000 * 1 * (1 - 0.00) = 2000
      ("3",),  # Grand Total = 1080 + 1600 + 2000 = 4680
  ]
  registration_menu(presets=test_presets)


if __name__ == "__main__":
  main()