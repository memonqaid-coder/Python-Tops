overs = [6, 12, 4, 15, 8, 2, 10, 14, 7, 9, 18, 5, 11, 3, 16, 20, 1, 13, 8, 19]

total_score = 0
big_overs = 0

for runs in overs:
  total_score += runs
  if runs >= 10:
    big_overs += 1

print("Team: Sabarmati Strikers")
print(f"Total Score: {total_score}")
print(f"Overs with 10 or more runs: {big_overs}\n")

cumulative = []
for i in range(len(overs)):
  if i == 0:
    cumulative.append(overs[0])
  else:
    cumulative.append(cumulative[i - 1] + overs[i])

print("--- Over-by-Over Breakdown ---")
for i in range(len(overs)):
  over_number = i + 1
  print(f"Over {over_number}: {overs[i]} runs (Running Total: {cumulative[i]})")

highest_runs = overs[0]
highest_over_idx = 0

lowest_runs = overs[0]
lowest_over_idx = 0

for i in range(1, len(overs)):
  if overs[i] > highest_runs:
    highest_runs = overs[i]
    highest_over_idx = i
  if overs[i] < lowest_runs:
    lowest_runs = overs[i]
    lowest_over_idx = i

highest_over_number = highest_over_idx + 1
lowest_over_number = lowest_over_idx + 1

print(f"\nHighest scoring over: Over {highest_over_number} ({highest_runs} runs)")
print(f"Lowest scoring over: Over {lowest_over_number} ({lowest_runs} runs)")