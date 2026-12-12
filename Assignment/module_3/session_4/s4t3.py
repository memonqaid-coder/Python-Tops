# pg_allotment.py

class InvalidRoomError(Exception):
    pass


class RoomFullError(Exception):
    pass


class DuplicateStudentError(Exception):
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
        raise DuplicateStudentError(f"Student '{name}' is already allotted to room '{existing_room}'.")

    capacity = rooms[room]
    occupants = allotments[room]

    if len(occupants) >= capacity:
        raise RoomFullError(f"Room '{room}' is already at full capacity ({capacity}).")

    occupants.append(name)
    return f"Allotted {name} to room {room} ({len(occupants)}/{capacity} occupied)."


def print_allotments():
    print("\n--- Current PG Allotments ---")
    for r_no, capacity in rooms.items():
        students = allotments[r_no]
        joined = ", ".join(students) if students else "Empty"
        print(f"{r_no} ({len(students)}/{capacity}): {joined}")


def menu_loop(entries=None):
    idx = 0
    while True:
        print("\n--- PG Allotment Menu ---")
        print("1. Allot a student to a room")
        print("2. View room allotments")
        print("3. Exit")

        if entries is not None:
            if idx < len(entries):
                choice = "1"
            else:
                choice = "3"
            print(f"Choose an option (1-3): {choice}")
        else:
            choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            if entries is not None:
                student_name, room_no = entries[idx]
                idx += 1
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
            print_allotments()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid option. Choose 1, 2, or 3.")


def main():
    test_entries = [
        ("Aarav Sharma", "R101"),
        ("Rohan Desai", "R101"),
        ("Kabir Mehta", "R999"),
        ("Meera Joshi", "R101"),
        ("Aarav Sharma", "R102"),
        ("Diya Patel", "R102"),
    ]
    menu_loop(entries=test_entries)
    print_allotments()


if __name__ == "__main__":
    main()