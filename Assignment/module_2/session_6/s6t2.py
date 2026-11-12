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

print("--- Tuition Class Monthly Fee Book ---")
for name, fee in fee_book.items():
  print(f"{name}: ₹{fee}")

paid_status = {}
for i in range(len(students)):
  paid_status[students[i]] = status[i]

print("\n--- Students with Pending Fee Status ---")
for name, stat in paid_status.items():
  if stat == "Pending":
    print(name)