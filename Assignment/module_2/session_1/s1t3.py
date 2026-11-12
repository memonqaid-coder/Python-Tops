members = [
    ["Aarav Patel", 28, "Ahmedabad", 2500, True],
    ["Diya Shah", 24, "Ahmedabad", 2200, True],
    ["Rohan Desai", 35, "Ahmedabad", 3000, False],
    ["Kavya Mehta", 31, "Ahmedabad", 2800, True],
    ["Vikram Joshi", 42, "Ahmedabad", 3500, False],
    ["Ananya Trivedi", 26, "Ahmedabad", 2400, True],
]

for member in members:
  if member[2] == "Ahmedabad":
    member[3] += 200

members[0][4] = False
members[3][4] = False

members[1][2] = "Rajkot"

for member in members[:]:
  if not member[4]:
    members.remove(member)

removed_record = members.pop(0)
print(f"Removed: {removed_record}")

print("\n--- Final Gym Members ---")
for member in members:
  print(
      f"Name: {member[0]}, Age: {member[1]}, City: {member[2]}, Monthly Fee:"
      f" ₹{member[3]}, Active: {member[4]}"
  )