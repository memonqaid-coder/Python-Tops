expenses = [
    [4500, 2000, 8000, 1500],
    [5200, 2200, 8000, 2000],
    [4800, 1900, 8000, 1200],
    [6000, 2500, 8000, 3000],
    [5500, 2100, 8000, 2500],
    [5000, 2000, 8000, 1800],
]

months = ["January", "February", "March", "April", "May", "June"]
categories = ["Food", "Transport", "Rent Share", "Entertainment"]

month_totals = [sum(row) for row in expenses]

print("--- Monthly Expense Totals ---")
for month, total in zip(months, month_totals):
  print(f"{month}: ₹{total}")

by_category = [[row[c] for row in expenses] for c in range(4)]

print("\n--- Category Expense Totals ---")
for cat, cat_values in zip(categories, by_category):
  cat_total = sum(cat_values)
  print(f"{cat}: ₹{cat_total}")

big_expenses = [
    (months[m_idx], categories[c_idx], amount)
    for m_idx, row in enumerate(expenses)
    for c_idx, amount in enumerate(row)
    if amount > 5000
]

print("\n--- Big Expenses (> ₹5,000) ---")
for item in big_expenses:
  print(item)

savings_plan = [
    [
        round(amount * 0.9) if c_idx in (1, 3) else amount
        for c_idx, amount in enumerate(row)
    ]
    for row in expenses
]

print("\n--- Savings Plan: Old vs New Monthly Totals ---")
for month, old_row, new_row in zip(months, expenses, savings_plan):
  old_total = sum(old_row)
  new_total = sum(new_row)
  print(f"{month} -> Old Total: ₹{old_total} | New Total: ₹{new_total}")