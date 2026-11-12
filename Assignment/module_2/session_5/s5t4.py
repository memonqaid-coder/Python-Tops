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


def calculate_monthly_bill(details):
  DAYS = 30
  BREAKFAST_RATE = 30
  LUNCH_RATE = 60
  DINNER_RATE = 60

  base_rent = details["rent"]
  meal_cost = 0
  if details["meals"]["breakfast"]:
    meal_cost += BREAKFAST_RATE * DAYS
  if details["meals"]["lunch"]:
    meal_cost += LUNCH_RATE * DAYS
  if details["meals"]["dinner"]:
    meal_cost += DINNER_RATE * DAYS

  return base_rent + meal_cost


def lookup_room(room_no):
  if room_no in rooms:
    details = rooms[room_no]
    occupant = details["occupant"]
    if occupant is None:
      print(f"Room {room_no}: Vacant")
    else:
      total_bill = calculate_monthly_bill(details)
      print(
          f"Room {room_no}: Occupied by {occupant} | Total Monthly Bill:"
          f" ₹{total_bill}"
      )
  else:
    print("Room not found")


print("--- Testing Room Lookup Feature ---")
print("Query: R102")
lookup_room("R102")

print("Query: R101")
lookup_room("R101")

print("Query: R999")
lookup_room("R999")