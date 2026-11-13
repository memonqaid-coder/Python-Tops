import s10t1_1

issue_day = 10
return_day = 31

days_overdue = s10t1_1.days_late(issue_day, return_day)
fine = s10t1_1.fine_amount(days_overdue)

print("--- Library Fine Calculation ---")
print(f"Issued on day {issue_day}, Returned on day {return_day}")
print(f"Days late: {days_overdue}")
print(f"Fine amount: ₹{fine}")