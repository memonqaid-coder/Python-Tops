import s10t3_1 as lib


def main():
  register = []

  while True:
    print("\n=== LIBRARY MANAGEMENT MENU ===")
    print("1. Issue book")
    print("2. Return book and show fine")
    print("3. Exit")

    choice = input("Enter choice (1-3): ")

    if choice == "1":
      member = input("Enter member name: ")
      title = input("Enter book title: ")
      issue_day = int(input("Enter issue day: "))
      lib.issue_book(register, member, title, issue_day)
      print(f"Book '{title}' issued to {member} on day {issue_day}.")

    elif choice == "2":
      member = input("Enter member name: ")
      return_day = int(input("Enter return day: "))

      found_record = None
      for record in register:
        if record["member"] == member:
          found_record = record
          break

      if found_record:
        issue_day = found_record["issue_day"]
        late_days = lib.days_late(issue_day, return_day)
        fine = lib.fine_amount(late_days)
        print(f"Member: {member} | Book: {found_record['title']}")
        print(f"Issued on day {issue_day}, Returned on day {return_day}")
        print(f"Allowed Loan Period: {lib.LOAN_DAYS} days")
        print(f"Days late: {late_days}")
        print(f"Fine amount: ₹{fine}")
        register.remove(found_record)
      else:
        print(f"No active book found for member {member}.")

    elif choice == "3":
      print("Exiting library system. Goodbye!")
      break
    else:
      print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
  main()