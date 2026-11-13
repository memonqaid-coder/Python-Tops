def monthly_emi(principal, annual_rate=10.5, years=3):
  r = annual_rate / 12 / 100
  n = years * 12
  emi = principal * r * ((1 + r) ** n) / (((1 + r) ** n) - 1)
  return emi


print("--- Loan EMI Calculator Tests ---")

emi_1 = monthly_emi(200000)
print(f"Call 1 (Principal ₹2,00,000, defaults): ₹{round(emi_1, 2):.2f}")

emi_2 = monthly_emi(200000, years=7)
print(f"Call 2 (Principal ₹2,00,000, years=7): ₹{round(emi_2, 2):.2f}")

emi_3 = monthly_emi(years=2, principal=250000, annual_rate=8)
print(
    "Call 3 (Keywords - years=2, principal=250000, annual_rate=8):"
    f" ₹{round(emi_3, 2):.2f}"
)