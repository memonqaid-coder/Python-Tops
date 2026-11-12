routes = (
    ("Sabarmati Shatabdi", "Ahmedabad", "Mumbai", "06:15", 492, True),
    ("Tapti Valley Express", "Surat", "Pune", "08:40", 412, True),
    ("Aravalli Mail", "Jaipur", "New Delhi", "14:20", 308, False),
    ("Deccan Queen Special", "Hyderabad", "Bengaluru", "19:50", 570, True),
    ("Ganga Sagar Passenger", "Varanasi", "Kolkata", "05:30", 680, False),
    ("Coromandel Coastal", "Chennai", "Visakhapatnam", "21:10", 795, True),
)

print("--- Indian Railways Fictional Timetable ---")
for route in routes:
  ac_status = "Yes" if route[5] else "No"
  print(
      f"{route[0]}: {route[1]} to {route[2]} | Departs: {route[3]} | Distance:"
      f" {route[4]} km | AC Available: {ac_status}"
  )