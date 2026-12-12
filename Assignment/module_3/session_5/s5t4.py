# gym_manager.py

PLAN_FEES = {
    "Basic": 800,
    "Standard": 1200,
    "Premium": 1800,
}


class Member:
  def __init__(self, name, plan, months):
    clean_name = name.strip()
    clean_plan = plan.strip().capitalize()
    clean_months = int(months)

    if clean_name == "":
      raise ValueError("Member name cannot be empty.")
    if clean_plan not in PLAN_FEES:
      raise ValueError(
          f"Invalid plan '{plan}'. Choose Basic, Standard, or Premium."
      )
    if clean_months < 1 or clean_months > 12:
      raise ValueError("Months must be between 1 and 12.")

    self.name = clean_name
    self.plan = clean_plan
    self.months = clean_months
    self.monthly_fee = PLAN_FEES[clean_plan]

  def total_fee(self):
    return self.monthly_fee * self.months

  def renew(self, extra_months):
    add_months = int(extra_months)
    if add_months <= 0:
      raise ValueError("extra_months must be a positive integer.")
    self.months += add_months
    return self.months

  def summary(self):
    return (
        f"Name: {self.name} | Plan: {self.plan} | "
        f"Monthly Fee: ₹{self.monthly_fee} | Months: {self.months} | "
        f"Total Fee: ₹{self.total_fee()}"
    )


def find_member(members, target_name):
  lookup = target_name.strip().lower()
  idx = 0
  while idx < len(members):
    if members[idx].name.lower() == lookup:
      return members[idx]
    idx += 1
  return None


def add_member_flow(members, preset=None):
  if preset is not None:
    raw_name, raw_plan, raw_months = preset
    print(f"Enter member name: {raw_name}")
    print(f"Enter plan (Basic/Standard/Premium): {raw_plan}")
    print(f"Enter months (1-12): {raw_months}")
  else:
    raw_name = input("Enter member name: ").strip()
    raw_plan = input("Enter plan (Basic/Standard/Premium): ").strip()
    raw_months = input("Enter months (1-12): ").strip()

  try:
    months_val = int(raw_months)
    member = Member(raw_name, raw_plan, months_val)
    members.append(member)
    print(f"Added member: {member.summary()}")
  except ValueError as err:
    print(f"Could not add member: {err}")


def show_all_members(members):
  print("\n--- All Gym Members ---")
  if len(members) == 0:
    print("No members registered yet.")
    print("Total Revenue: ₹0")
    return

  total_revenue = 0
  idx = 0
  while idx < len(members):
    m = members[idx]
    print(f"{idx + 1}. {m.summary()}")
    total_revenue += m.total_fee()
    idx += 1

  print(f"Total Revenue: ₹{total_revenue}")


def renew_member_flow(members, preset=None):
  if preset is not None:
    target_name, extra_raw = preset
    print(f"Enter member name to renew: {target_name}")
    print(f"Enter extra months to add: {extra_raw}")
  else:
    target_name = input("Enter member name to renew: ").strip()
    extra_raw = input("Enter extra months to add: ").strip()

  member = find_member(members, target_name)
  if member is None:
    print("Member not found")
    return

  try:
    extra_months = int(extra_raw)
    member.renew(extra_months)
    print(
        f"Renewed {member.name} by {extra_months} months "
        f"(now {member.months} months). New Total Fee: ₹{member.total_fee()}"
    )
  except ValueError as err:
    print(f"Could not renew membership: {err}")


def menu_loop(actions=None):
  members = []
  step = 0

  while True:
    print("\n--- Gym Manager Menu ---")
    print("1. Add member")
    print("2. Show all")
    print("3. Exit")
    print("4. Renew membership")

    if actions is not None:
      if step < len(actions):
        item = actions[step]
        step += 1
        choice = item[0]
      else:
        choice = "3"
      print(f"Choose an option (1-4): {choice}")
    else:
      choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
      preset = item[1] if actions is not None else None
      add_member_flow(members, preset=preset)
    elif choice == "2":
      show_all_members(members)
    elif choice == "3":
      print("Exiting...")
      break
    elif choice == "4":
      preset = item[1] if actions is not None else None
      renew_member_flow(members, preset=preset)
    else:
      print("Invalid option. Choose 1, 2, 3, or 4.")


def main():
  test_actions = [
      ("1", ("Aarav Sharma", "Basic", "3")),  # 800 * 3 = 2400
      ("1", ("Meera Joshi", "Standard", "4")),  # 1200 * 4 = 4800
      ("1", ("Rohan Desai", "Premium", "2")),  # 1800 * 2 = 3600
      ("4", ("Unknown Person", "2")),  # -> Member not found
      ("4", ("Meera Joshi", "2")),  # 4 + 2 = 6 months -> 1200 * 6 = 7200
      ("2",),
      ("3",),
  ]
  menu_loop(actions=test_actions)


if __name__ == "__main__":
  main()