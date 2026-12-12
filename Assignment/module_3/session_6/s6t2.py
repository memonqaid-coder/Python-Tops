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


class ElectricCar(FourWheeler):
  CHARGING_RATE_PER_UNIT = 12

  def __init__(self, reg_no, owner, hours, battery_kwh):
    super().__init__(reg_no, owner, hours)
    self.battery_kwh = float(battery_kwh)

  def charging_cost(self, units):
    return float(units) * self.CHARGING_RATE_PER_UNIT


def main():
  car = FourWheeler("GJ05AB1234", "Aarav Sharma", 3)
  bike = TwoWheeler("GJ05CD5678", "Meera Joshi", 5)
  ev = ElectricCar("GJ05EF9012", "Rohan Desai", 2, battery_kwh=50)

  print(
      f"FourWheeler ({car.reg_no}, {car.owner}, {car.hours:g} hrs @"
      f" ₹{car.rate:g}/hr): ₹{car.parking_charge():g}"
  )
  print(
      f"TwoWheeler ({bike.reg_no}, {bike.owner}, {bike.hours:g} hrs @"
      f" ₹{bike.rate:g}/hr): ₹{bike.parking_charge():g}"
  )
  print(
      f"ElectricCar ({ev.reg_no}, {ev.owner}, {ev.battery_kwh:g} kWh,"
      f" {ev.hours:g} hrs @ ₹{ev.rate:g}/hr): Parking ="
      f" ₹{ev.parking_charge():g}, Charging (10 units @ ₹12) ="
      f" ₹{ev.charging_cost(10):g}"
  )


if __name__ == "__main__":
  main()