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


class ValetService:
  def valet_fee(self):
    return 50


class ValetElectricCar(ElectricCar, ValetService):
  def __init__(self, reg_no, owner, hours, battery_kwh):
    ElectricCar.__init__(self, reg_no, owner, hours, battery_kwh)

  def bill(self, units):
    return self.parking_charge() + self.charging_cost(units) + self.valet_fee()


def day_end_report(vehicles):
  print("\n--- Day-End Parking Report ---")
  total_parking_revenue = 0.0
  idx = 0
  while idx < len(vehicles):
    vehicle = vehicles[idx]
    charge = vehicle.parking_charge()
    print(
        f"Class: {type(vehicle).__name__} | Reg No: {vehicle.reg_no} |"
        f" Parking Charge: ₹{charge:g}"
    )
    total_parking_revenue += charge
    idx += 1

  print(f"Total Parking Revenue: ₹{total_parking_revenue:g}")


def main():
  vehicles = [
      Vehicle("GJ05AA1001", "Kiran Patel", 1, 20),  # 20
      TwoWheeler("GJ05BB2002", "Aarav Sharma", 5),  # 50
      TwoWheeler("GJ05CC3003", "Meera Joshi", 2),  # 20
      FourWheeler("GJ05DD4004", "Rohan Desai", 3),  # 90
      FourWheeler("GJ05EE5005", "Diya Patel", 4),  # 120
      ElectricCar("GJ05FF6006", "Kabir Mehta", 2, 50),  # 60
      ElectricCar("GJ05GG7007", "Ananya Roy", 3, 60),  # 90
      ValetElectricCar("GJ05HH8008", "Vikram Shah", 2, 50),  # 60
  ]
  day_end_report(vehicles)


if __name__ == "__main__":
  main()