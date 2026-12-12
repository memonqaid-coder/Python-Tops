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


def main():
    print(allot("Aarav Sharma", "R101"))
    print(allot("Rohan Desai", "R101"))
    print(allot("Meera Joshi", "R102"))
    print(allot("Diya Patel", "R102"))


if __name__ == "__main__":
    main()