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


print("--- Original Routes Tuple ---")
for r in routes:
  print(r)

updated_routes = reschedule(routes, 0, "07:00")

print(
    "\n--- Updated Routes Tuple (After Rescheduling Index 0 to 07:00) ---"
)
for r in updated_routes:
  print(r)

print("\n--- Testing Invalid Index ---")
reschedule(routes, 99, "12:00")