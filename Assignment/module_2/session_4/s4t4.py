routes = (
    ("Sabarmati Shatabdi", "Ahmedabad", "Mumbai", "06:15", 492, True),
    ("Tapti Valley Express", "Surat", "Pune", "08:40", 412, True),
    ("Aravalli Mail", "Jaipur", "New Delhi", "14:20", 308, False),
    ("Deccan Queen Special", "Hyderabad", "Bengaluru", "19:50", 570, True),
    ("Ganga Sagar Passenger", "Varanasi", "Kolkata", "05:30", 680, False),
    ("Coromandel Coastal", "Chennai", "Visakhapatnam", "21:10", 795, True),
)


def reschedule(routes_tuple, index, new_time):
  if index < 0 or index >= len(routes_tuple):
    print("Invalid route number")
    return routes_tuple

  routes_list = []
  for r in routes_tuple:
    routes_list.append(list(r))

  routes_list[index][3] = new_time

  new_routes_list = []
  for r in routes_list:
    new_routes_list.append(tuple(r))

  return tuple(new_routes_list)


def fare(route):
  distance = route[4]
  is_ac = route[5]

  if is_ac:
    calculated_fare = distance * 2.10
  else:
    calculated_fare = distance * 1.20

  return round(calculated_fare, 2)


print("--- Indian Railways Fictional Timetable ---")
for route in routes:
  ac_status = "Yes" if route[5] else "No"
  print(
      f"{route[0]}: {route[1]} to {route[2]} | Departs: {route[3]} | Distance:"
      f" {route[4]} km | AC Available: {ac_status}"
  )

print("\n--- Fare Table ---")
for route in routes:
  train_fare = fare(route)
  print(f"{route[0]} ({route[1]} -> {route[2]}): ₹{train_fare:.2f}")

print("\n--- Testing Reschedule Function ---")
print("1. Reschedule index 2 ('Aravalli Mail') to 15:00:")
routes = reschedule(routes, 2, "15:00")

print("\n2. Reschedule invalid index 8:")
reschedule(routes, 8, "12:00")