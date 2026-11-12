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


def lists_to_dict(keys, values):
  if len(keys) != len(values):
    print("Lists differ in length")
    return {}

  result_dict = {}
  for i in range(len(keys)):
    result_dict[keys[i]] = values[i]
  return result_dict


print("--- Testing lists_to_dict Function ---")

print("Test 1 (8 names, 8 fees):")
fee_book = lists_to_dict(students, fees)
print(fee_book)

print("\nTest 2 (8 names, 7 fees):")
short_fees = [1500, 1200, 2000, 1800, 950, 2200, 1400]
invalid_fee_book = lists_to_dict(students, short_fees)
print(invalid_fee_book)