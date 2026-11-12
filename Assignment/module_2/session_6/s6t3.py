students = [
    "Aarav Patel",
    "Diya Sharma",
    "Kabir Desai",
    "Ananya Joshi",
    "Vihaan Shah",
    "Meera Nair",
    "Rohan Mehta",
    "Kavya Verma",
]

fees = [1500, 1200, 2000, 1800, 950, 2200, 1400, 2500]
status = ["Paid", "Pending", "Paid", "Pending", "Paid", "Pending", "Paid", "Paid"]

fee_book = dict(zip(students, fees))

paid_status = {}
for i in range(len(students)):
  paid_status[students[i]] = status[i]

ledger = {}
for name, fee in fee_book.items():
  ledger[name] = {"fee": fee, "status": paid_status[name]}

print("--- Tuition Class Ledger ---")
for name, details in ledger.items():
  print(f"{name} -> Fee: ₹{details['fee']} | Status: {details['status']}")

total_pending = 0
paid_count = 0

for name, details in ledger.items():
  if details["status"] == "Pending":
    total_pending += details["fee"]
  elif details["status"] == "Paid":
    paid_count += 1

print("-" * 50)
print(f"Total Pending Amount: ₹{total_pending}")
print(f"Number of Students Paid: {paid_count}")