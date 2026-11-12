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

fee_book = dict(zip(students, fees))

print("--- Tuition Class Monthly Fee Book ---")
for name, fee in fee_book.items():
  print(f"{name}: ₹{fee}")