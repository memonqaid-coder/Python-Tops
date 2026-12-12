# pg_allotment.py


class InvalidRoomError(Exception):
  pass


class RoomFullError(Exception):
  pass


class DuplicateStudentError(Exception):
  pass


class StudentNotFoundError(Exception):
  pass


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


def find_student_room(student_name):
  for r_no, students in allotments.items():
    if student_name in students:
      return r_no
  return None


def allot(student_name, room_no):
  name = student_name.strip()
  room = room_no.strip()

  if room not in rooms:
    raise InvalidRoomError(f"Room '{room}' does not exist.")

  existing_room = find_student_room(name)
  if existing_room is not None:
    raise DuplicateStudentError(
        f"Student '{name}' is already allotted to room '{existing_room}'."
    )

  capacity = rooms[room]
  occupants = allotments[room]

  if len(occupants) >= capacity:
    raise RoomFullError(f"Room '{room}' is already at full capacity ({capacity}).")

  occupants.append(name)
  return f"Allotted {name} to room {room} ({len(occupants)}/{capacity} occupied)."


def vacate(student_name):
  name = student_name.strip()
  room = find_student_room(name)

  if room is None:
    raise StudentNotFoundError(
        f"Student '{name}' is not currently allotted to any room."
    )

  allotments[room].remove(name)
  return (
      f"Vacated {name} from room {room}"
      f" ({len(allotments[room])}/{rooms[room]} occupied)."
  )


def print_allotments():
  print("\n--- Current PG Allotments ---")
  for r_no, capacity in rooms.items():
    students = allotments[r_no]
    joined = ", ".join(students) if students else "Empty"
    print(f"{r_no} ({len(students)}/{capacity}): {joined}")


def menu_loop(actions=None):
  idx = 0
  while True:
    print("\n--- PG Allotment Menu ---")
    print("1. Allot a student to a room")
    print("2. Vacate a student from a room")
    print("3. View room allotments")
    print("4. Exit")

    if actions is not None:
      if idx < len(actions):
        item = actions[idx]
        idx += 1
        choice = item[0]
      else:
        choice = "4"
      print(f"Choose an option (1-4): {choice}")
    else:
      choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
      if actions is not None:
        _, student_name, room_no = item
        print(f"Enter student name: {student_name}")
        print(f"Enter room number: {room_no}")
      else:
        student_name = input("Enter student name: ").strip()
        room_no = input("Enter room number: ").strip()

      try:
        message = allot(student_name, room_no)
        print(message)
      except InvalidRoomError as err:
        print(err)
      except RoomFullError as err:
        print(err)
      except DuplicateStudentError as err:
        print(err)
    elif choice == "2":
      if actions is not None:
        _, student_name = item
        print(f"Enter student name to vacate: {student_name}")
      else:
        student_name = input("Enter student name to vacate: ").strip()

      try:
        message = vacate(student_name)
        print(message)
      except StudentNotFoundError as err:
        print(err)
    elif choice == "3":
      print_allotments()
    elif choice == "4":
      print("Exiting...")
      break
    else:
      print("Invalid option. Choose 1, 2, 3, or 4.")


def main():
  test_actions = [
      ("1", "Aarav Sharma", "R101"),
      ("1", "Rohan Desai", "R101"),
      ("2", "Never Allotted"),
      ("2", "Aarav Sharma"),
      ("3",),
      ("4",),
  ]
  menu_loop(actions=test_actions)


if __name__ == "__main__":
  main()