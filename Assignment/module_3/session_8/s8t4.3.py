# hardware_shop/bill_numbers.py
import random

issued_bills = []


def new_bill_number():
  while True:
    code = random.randint(1000, 9999)
    bill_no = f"HW-{code}"
    if bill_no not in issued_bills:
      issued_bills.append(bill_no)
      return bill_no