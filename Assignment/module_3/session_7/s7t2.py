# fest_passes.py


class FestPass:
  def __init__(self, holder):
    self.holder = holder.strip()

  def price(self):
    return 500

  def perks(self):
    return "General fest entry and access to main stage shows."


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


def print_receipt(pass_obj):
  pass_price = pass_obj.price()
  pass_perks = pass_obj.perks()
  print(
      f"Holder: {pass_obj.holder} | Price: ₹{pass_price} | Perks: {pass_perks}"
  )


def main():
  passes = [
      StudentPass("Aarav Sharma"),
      StudentPass("Diya Patel"),
      StudentPass("Kabir Mehta"),
      AlumniPass("Meera Joshi"),
      AlumniPass("Ananya Roy"),
      VIPPass("Rohan Desai"),
      FestPass("Kiran Patel"),
      FestPass("Vikram Shah"),
  ]

  total = 0
  idx = 0
  while idx < len(passes):
    current_pass = passes[idx]
    print_receipt(current_pass)
    total += current_pass.price()
    idx += 1

  print(f"Total Pass Revenue: ₹{total}")


if __name__ == "__main__":
  main()