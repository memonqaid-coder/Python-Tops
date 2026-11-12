rooms = {
    "R101": {"occupant": "Meet Patel", "rent": 8500, "sharing": 1},
    "R102": {"occupant": None, "rent": 6000, "sharing": 2},
    "R103": {"occupant": "Riya Desai", "rent": 4500, "sharing": 3},
    "R201": {"occupant": "Harshil Shah", "rent": 9000, "sharing": 1},
    "R202": {"occupant": "Nidhi Mehta", "rent": 5500, "sharing": 2},
    "R203": {"occupant": None, "rent": 4000, "sharing": 3},
}


def print_register(title):
  print(f"\n--- {title} ---")
  for room_no, details in rooms.items():
    occupant_name = (
        details["occupant"] if details["occupant"] is not None else "Vacant"
    )
    print(
        f"Room: {room_no} | Occupant: {occupant_name} | Rent:"
        f" ₹{details['rent']} | Sharing: {details['sharing']}"
    )


print_register("Surat PG Room Register (BEFORE Changes)")

for room_no, details in rooms.items():
  if details["sharing"] == 1:
    details["rent"] = round(details["rent"] * 1.10)

rooms["R103"]["occupant"] = "Meera Joshi"

rooms["R202"]["occupant"] = None

print_register("Surat PG Room Register (AFTER Changes)")