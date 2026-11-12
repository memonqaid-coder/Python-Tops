overs = [6, 12, 4, 15, 8, 2, 10, 14, 7, 9, 18, 5, 11, 3, 16, 20, 1, 13, 8, 19]

total_score = 0
big_overs = 0

for runs in overs:
  total_score += runs
  if runs >= 10:
    big_overs += 1

print("Team: Sabarmati Strikers")
print(f"Total Score: {total_score}")
print(f"Overs with 10 or more runs: {big_overs}")