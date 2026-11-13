def monthly_emi(principal, annual_rate=10.5, years=3):
  r = annual_rate / 12 / 100
  n = years * 12
  emi = principal * r * ((1 + r) ** n) / (((1 + r) ** n) - 1)
  return emi


def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):
  emi = monthly_emi(
      principal=principal, annual_rate=annual_rate, years=years
  )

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


print("--- Loan Summary Test ---")
summary = loan_summary(300000, fee_percent=0.5)

print(f"Monthly EMI: ₹{summary[0]}")
print(f"Total Payable: ₹{summary[1]}")
print(f"Total Interest: ₹{summary[2]}")
print(f"Processing Fee: ₹{summary[3]}")