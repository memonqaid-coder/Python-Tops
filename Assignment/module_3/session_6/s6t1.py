# parking_system.py


class Vehicle:
  def __init__(self, reg_no, owner, hours, rate):
    self.reg_no = reg_no.strip().upper()
    self.owner = owner.strip()
    self.hours = float(hours)
    self.rate = float(rate)

  def parking_charge(self):
    return self.hours * self.rate


class TwoWheeler(Vehicle):
  def __init__(self, reg_no, owner, hours):
    super().__init__(reg_no, owner, hours, rate=10)


class FourWheeler(Vehicle):
  def __init__(self, reg_no, owner, hours):
    super().__init__(reg_no, owner, hours, rate=30)


def main():
  car = FourWheeler("GJ05AB1234", "Aarav Sharma", 3)
  bike = TwoWheeler("GJ05CD5678", "Meera Joshi", 5)

  print(
      f"FourWheeler ({car.reg_no}, {car.owner}, {car.hours:g} hrs @"
      f" ₹{car.rate:g}/hr): ₹{car.parking_charge():g}"
  )
  print(
      f"TwoWheeler ({bike.reg_no}, {bike.owner}, {bike.hours:g} hrs @"
      f" ₹{bike.rate:g}/hr): ₹{bike.parking_charge():g}"
  )


if __name__ == "__main__":
  main()