members = [
    ["Aarav Patel", 28, "Ahmedabad", 2500, True],
    ["Diya Shah", 24, "Ahmedabad", 2200, True],
    ["Rohan Desai", 35, "Ahmedabad", 3000, False],
    ["Kavya Mehta", 31, "Ahmedabad", 2800, True],
    ["Vikram Joshi", 42, "Ahmedabad", 3500, False],
    ["Ananya Trivedi", 26, "Ahmedabad", 2400, True],
]

while True:
  print("\n--- Gym Management Menu ---")
  print("1. Show all members")
  print("2. Update fee by name")
  print("3. Remove by name")
  print("4. Exit")

  choice = input("Enter your choice (1-4): ").strip()

  if choice == "1":
    print("\n--- Current Gym Members ---")
    if not members:
      print("No members found.")
    for member in members:
      print(
          f"Name: {member[0]}, Age: {member[1]}, City: {member[2]}, Monthly Fee:"
          f" ₹{member[3]}, Active: {member[4]}"
      )

  elif choice == "2":
    target_name = input("Enter member name to update fee: ").strip()
    try:
      new_fee = float(input("Enter new monthly fee in ₹: "))
    except ValueError:
      print("Invalid fee input. Please enter a number.")
      continue

    found = False
    for i in range(len(members)):
      if members[i][0].lower() == target_name.lower():
        members[i][3] = new_fee
        print(f"Updated fee for {members[i][0]} to ₹{new_fee}.")
        found = True
        break
    if not found:
      print("Member not found")

  elif choice == "3":
    target_name = input("Enter member name to remove: ").strip()
    found = False
    for i in range(len(members)):
      if members[i][0].lower() == target_name.lower():
        removed = members.pop(i)
        print(f"Removed: {removed}")
        found = True
        break
    if not found:
      print("Member not found")

  elif choice == "4":
    print("Exiting gym management system. Goodbye!")
    break
  else:
    print("Invalid choice. Please enter a number between 1 and 4.")