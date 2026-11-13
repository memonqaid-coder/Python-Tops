expenses = [
    [4500, 2000, 8000, 1500],
    [5200, 2200, 8000, 2000],
    [4800, 1900, 8000, 1200],
    [6000, 2500, 8000, 3000],
    [5500, 2100, 8000, 2500],
    [5000, 2000, 8000, 1800],
]

months = ["January", "February", "March", "April", "May", "June"]

month_totals = [sum(row) for row in expenses]

print("--- Monthly Expense Totals ---")
for month, total in zip(months, month_totals):
  print(f"{month}: ₹{total}")