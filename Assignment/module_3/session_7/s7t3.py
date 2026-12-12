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


def print_receipt(pass_obj):
  pass_price = pass_obj.price()
  pass_perks = pass_obj.perks()
  print(
      f"Holder: {pass_obj.holder} | Price: ₹{pass_price} | Perks: {pass_perks}"
  )


def main():
  student = StudentPass("Aarav Sharma")
  alumni = AlumniPass("Meera Joshi")

  print(f"StudentPass group_price(): ₹{student.group_price():g}")
  print(f"StudentPass group_price(4): ₹{student.group_price(4):g}")
  print(f"StudentPass group_price(4, 10): ₹{student.group_price(4, 10):g}")
  print(f"AlumniPass group_price(2, 25): ₹{alumni.group_price(2, 25):g}")


if __name__ == "__main__":
  main()