def monthly_emi(principal, annual_rate, years):
  r = annual_rate / 12 / 100
  n = years * 12
  emi = principal * r * ((1 + r) ** n) / (((1 + r) ** n) - 1)
  return emi


emi_amount = monthly_emi(500000, 9, 5)
print(f"Monthly EMI: ₹{round(emi_amount, 2):.2f}")