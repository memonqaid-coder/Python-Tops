rooms = {
    "R101": {
        "occupant": "Meet Patel",
        "rent": 8500,
        "sharing": 1,
        "meals": {"breakfast": True, "lunch": True, "dinner": True},
    },
    "R102": {
        "occupant": None,
        "rent": 6000,
        "sharing": 2,
        "meals": {"breakfast": True, "lunch": False, "dinner": True},
    },
    "R103": {
        "occupant": "Riya Desai",
        "rent": 4500,
        "sharing": 3,
        "meals": {"breakfast": False, "lunch": True, "dinner": True},
    },
    "R201": {
        "occupant": "Harshil Shah",
        "rent": 9000,
        "sharing": 1,
        "meals": {"breakfast": True, "lunch": True, "dinner": True},
    },
    "R202": {
        "occupant": "Nidhi Mehta",
        "rent": 5500,
        "sharing": 2,
        "meals": {"breakfast": True, "lunch": True, "dinner": False},
    },
    "R203": {
        "occupant": None,
        "rent": 4000,
        "sharing": 3,
        "meals": {"breakfast": False, "lunch": False, "dinner": False},
    },
}


def print_register(title):
  print(f"\n--- {title} ---")
  for room_no, details in rooms.items():
    occupant_name = (
        details["occupant"] if details["occupant"] is not None else "Vacant"
    )
    print(
        f"Room: {room_no} | Occupant: {occupant_name} | Rent:"
        f" ₹{details['rent']} | Sharing: {details['sharing']} | Meals:"
        f" {details['meals']}"
    )


print_register("Surat PG Room Register with Meal Subscriptions")

print("\n--- Monthly Bills for Occupied Rooms (30-Day Month) ---")
DAYS = 30
BREAKFAST_RATE = 30
LUNCH_RATE = 60
DINNER_RATE = 60

for room_no, details in rooms.items():
  if details["occupant"] is not None:
    base_rent = details["rent"]
    meal_cost = 0

    if details["meals"]["breakfast"]:
      meal_cost += BREAKFAST_RATE * DAYS
    if details["meals"]["lunch"]:
      meal_cost += LUNCH_RATE * DAYS
    if details["meals"]["dinner"]:
      meal_cost += DINNER_RATE * DAYS

    total_monthly_bill = base_rent + meal_cost

    print(
        f"Room {room_no} ({details['occupant']}): Rent ₹{base_rent} +"
        f" Meals ₹{meal_cost} = Total ₹{total_monthly_bill}"
    )