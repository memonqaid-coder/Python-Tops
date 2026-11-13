def monthly_emi(principal, annual_rate=10.5, years=3):
  r = annual_rate / 12 / 100
  n = years * 12
  emi = principal * r * ((1 + r) ** n) / (((1 + r) ** n) - 1)
  return emi


def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):
  emi = monthly_emi(principal=principal, annual_rate=annual_rate, years=years)
  n = years * 12
  total_payable = emi * n
  total_interest = total_payable - principal
  processing_fee = principal * (fee_percent / 100)

  return (
      round(emi, 2),
      round(total_payable, 2),
      round(total_interest, 2),
      round(processing_fee, 2),
  )


def main():
  while True:
    print("\n=== LOAN EMI CALCULATOR MENU ===")
    print("1. Quick EMI")
    print("2. Full summary")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
      principal = float(input("Enter principal amount (₹): "))
      annual_rate = float(input("Enter annual interest rate (%): "))
      years = int(input("Enter loan tenure in years: "))

      emi = monthly_emi(
          principal=principal, annual_rate=annual_rate, years=years
      )
      print(f"Monthly EMI: ₹{round(emi, 2):.2f}")

    elif choice == "2":
      principal = float(input("Enter principal amount (₹): "))
      annual_rate = float(input("Enter annual interest rate (%): "))
      years = int(input("Enter loan tenure in years: "))

      summary = loan_summary(
          principal=principal, annual_rate=annual_rate, years=years
      )
      print(f"Monthly EMI: ₹{summary[0]}")
      print(f"Total Payable: ₹{summary[1]}")
      print(f"Total Interest: ₹{summary[2]}")
      print(f"Processing Fee: ₹{summary[3]}")

    elif choice == "3":
      print("Exiting calculator. Thank you!")
      break
    else:
      print("Error: Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
  main()