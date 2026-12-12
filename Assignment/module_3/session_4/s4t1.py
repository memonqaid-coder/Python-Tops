# pg_allotment.py

rooms = {
    "R101": 2,
    "R102": 3,
    "R103": 2,
    "R104": 3,
    "R105": 2,
    "R106": 3,
}

allotments = {
    "R101": [],
    "R102": [],
    "R103": [],
    "R104": [],
    "R105": [],
    "R106": [],
}


def allot(student_name, room_no):
  name = student_name.strip()
  room = room_no.strip()

  if room not in rooms:
    return f"Room {room} not found."

  capacity = rooms[room]
  occupants = allotments[room]

  if len(occupants) >= capacity:
    return f"Room {room} is full (capacity {capacity}). Cannot allot {name}."

  occupants.append(name)
  return f"Allotted {name} to room {room} ({len(occupants)}/{capacity} occupied)."


def main():
  print(allot("Aarav Sharma", "R101"))
  print(allot("Rohan Desai", "R101"))
  print(allot("Meera Joshi", "R102"))
  print(allot("Diya Patel", "R102"))


if __name__ == "__main__":
  main()