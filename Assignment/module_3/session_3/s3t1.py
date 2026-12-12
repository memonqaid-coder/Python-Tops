# emi_calculator.py


def calculate_emi(principal, annual_rate, months):
  principal = float(principal)
  annual_rate = float(annual_rate)
  months = int(months)

  if months <= 0:
    return 0.0

  r = annual_rate / 12.0 / 100.0
  if r == 0.0:
    return principal / months

  factor = (1.0 + r) ** months
  emi = principal * r * factor / (factor - 1.0)
  return emi


def main():
  principal = float(input("Enter principal amount (₹): ").strip())
  annual_rate = float(input("Enter annual interest rate (%): ").strip())
  months = int(input("Enter tenure in months: ").strip())

  emi = calculate_emi(principal, annual_rate, months)
  total_payable = emi * months
  total_interest = total_payable - principal

  print(f"Monthly EMI: ₹{emi:.2f}")
  print(f"Total Payable: ₹{total_payable:.2f}")
  print(f"Total Interest: ₹{total_interest:.2f}")


if __name__ == "__main__":
  main()