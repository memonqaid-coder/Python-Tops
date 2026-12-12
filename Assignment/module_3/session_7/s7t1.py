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


def main():
  passes = [
      FestPass("Kiran Patel"),
      StudentPass("Aarav Sharma"),
      AlumniPass("Meera Joshi"),
      VIPPass("Rohan Desai"),
  ]

  idx = 0
  while idx < len(passes):
    p = passes[idx]
    print(
        f"{type(p).__name__} ({p.holder}) -> Price: ₹{p.price()} | Perks:"
        f" {p.perks()}"
    )
    idx += 1


if __name__ == "__main__":
  main()