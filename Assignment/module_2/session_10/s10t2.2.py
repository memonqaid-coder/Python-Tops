import s10t2_1
from s10t2_1 import books_of, issue_book

library_register = []

issue_book(library_register, "Aarav Patel", "Python Programming", 1)
issue_book(library_register, "Aarav Patel", "Data Structures & Algorithms", 3)
issue_book(library_register, "Diya Sharma", "Advanced Mathematics", 2)
issue_book(library_register, "Diya Sharma", "Modern Physics", 5)
issue_book(library_register, "Kabir Desai", "Organic Chemistry", 4)

members = ["Aarav Patel", "Diya Sharma", "Kabir Desai"]

print("--- Member Issued Books Register ---")
for member in members:
  borrowed_books = books_of(library_register, member)
  print(f"Member: {member} | Books: {borrowed_books}")