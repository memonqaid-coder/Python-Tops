def analyze_innings(team_name, overs):
  print(f"=== Team: {team_name} ===")

  total_score = 0
  big_overs = 0

  for runs in overs:
    total_score += runs
    if runs >= 10:
      big_overs += 1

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

  print(
      f"\nHighest scoring over: Over {highest_over_idx + 1} ({highest_runs}"
      " runs)"
  )
  print(
      f"Lowest scoring over: Over {lowest_over_idx + 1} ({lowest_runs} runs)"
  )

  milestones = {"50": "not reached", "100": "not reached", "150": "not reached"}

  for i in range(len(cumulative)):
    over_num = i + 1
    if milestones["50"] == "not reached" and cumulative[i] >= 50:
      milestones["50"] = over_num
    if milestones["100"] == "not reached" and cumulative[i] >= 100:
      milestones["100"] = over_num
    if milestones["150"] == "not reached" and cumulative[i] >= 150:
      milestones["150"] = over_num

  print("\n--- Milestone Reached (First Time) ---")
  for target in ["50", "100", "150"]:
    val = milestones[target]
    res = f"Over {val}" if val != "not reached" else "not reached"
    print(f"Reached {target}: {res}")
  print("\n" + "=" * 40 + "\n")


overs_20 = [6, 12, 4, 15, 8, 2, 10, 14, 7, 9, 18, 5, 11, 3, 16, 20, 1, 13, 8, 19]
analyze_innings("Sabarmati Strikers (20 Overs)", overs_20)

overs_8 = [8, 12, 6, 4, 15, 3, 9, 5]
analyze_innings("Sabarmati Strikers Short Innings (8 Overs)", overs_8)