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


def prompt_inputs():
  while True:
    try:
      principal = float(input("Enter principal amount (₹): ").strip())
      annual_rate = float(input("Enter annual interest rate (%): ").strip())
      months = int(input("Enter tenure in months: ").strip())

      if principal <= 0 or annual_rate < 0 or months <= 0:
        print(
            "Please enter positive values for principal and months, and a"
            " non-negative interest rate."
        )
        continue

      return principal, annual_rate, months
    except ValueError:
      print(
          "Invalid number entered. Please enter valid numeric values (for"
          " example: 500000, 9.5, 60)."
      )


def main():
  principal, annual_rate, months = prompt_inputs()

  emi = calculate_emi(principal, annual_rate, months)
  total_payable = emi * months
  total_interest = total_payable - principal

  print(f"Monthly EMI: ₹{emi:.2f}")
  print(f"Total Payable: ₹{total_payable:.2f}")
  print(f"Total Interest: ₹{total_interest:.2f}")


if __name__ == "__main__":
  main()