# fee_db.py
import os
import pymysql

DB_CONFIG = {
    "host": os.environ.get("DB_HOST", "localhost"),
    "port": int(os.environ.get("DB_PORT", "3306")),
    "user": os.environ.get("DB_USER", "root"),
    "password": os.environ.get("DB_PASSWORD", ""),
}

DB_NAME = "tuition_fee_db"

CREATE_DB_SQL = "CREATE DATABASE IF NOT EXISTS `tuition_fee_db`"

CREATE_TABLE_SQL = (
    "CREATE TABLE IF NOT EXISTS students ("
    "id INT AUTO_INCREMENT PRIMARY KEY, "
    "name VARCHAR(100) NOT NULL, "
    "class_name VARCHAR(50) NOT NULL, "
    "monthly_fee DECIMAL(10, 2) NOT NULL"
    ")"
)

INSERT_STUDENT_SQL = (
    "INSERT INTO students (name, class_name, monthly_fee) "
    "VALUES (%s, %s, %s)"
)

SELECT_ALL_STUDENTS_SQL = (
    "SELECT id, name, class_name, monthly_fee "
    "FROM students ORDER BY id"
)

SELECT_BY_CLASS_SQL = (
    "SELECT id, name, class_name, monthly_fee "
    "FROM students WHERE class_name = %s ORDER BY id"
)

SAMPLE_STUDENTS = [
    ("Aarav Patel", "Class 8", 800),
    ("Diya Shah", "Class 8", 950),
    ("Rohan Mehta", "Class 9", 1200),
    ("Ananya Joshi", "Class 10", 1500),
    ("Kabir Desai", "Class 7", 650),
    ("Meera Nair", "Class 10", 1800),
]


def init_database(config=None, db_name=DB_NAME):
  cfg = dict(DB_CONFIG if config is None else config)
  server_conn = pymysql.connect(**cfg)
  try:
    with server_conn.cursor() as cursor:
      cursor.execute(CREATE_DB_SQL)
    server_conn.commit()
  finally:
    server_conn.close()

  db_cfg = dict(cfg)
  db_cfg["database"] = db_name
  db_conn = pymysql.connect(**db_cfg)
  try:
    with db_conn.cursor() as cursor:
      cursor.execute(CREATE_TABLE_SQL)
    db_conn.commit()
  finally:
    db_conn.close()

  print("Table ready")


def add_student(name, class_name, monthly_fee, config=None, db_name=DB_NAME):
  clean_name = str(name).strip()
  clean_class = str(class_name).strip()
  fee_value = float(monthly_fee)

  if not clean_name:
    raise ValueError("Student name cannot be empty.")
  if not clean_class:
    raise ValueError("Class name cannot be empty.")
  if fee_value < 0:
    raise ValueError("Monthly fee cannot be negative.")

  db_cfg = dict(DB_CONFIG if config is None else config)
  db_cfg["database"] = db_name
  conn = pymysql.connect(**db_cfg)
  try:
    with conn.cursor() as cursor:
      cursor.execute(INSERT_STUDENT_SQL, (clean_name, clean_class, fee_value))
    conn.commit()
    print(f"Added student: {clean_name} ({clean_class}) - ₹{fee_value:g}/month")
  finally:
    conn.close()


def print_student_rows(rows):
  if not rows:
    print("No students found")
    return

  print(f"{'ID':<5} {'Name':<20} {'Class':<12} {'Monthly Fee':>12}")
  print("-" * 52)
  idx = 0
  while idx < len(rows):
    student_id, name, class_name, monthly_fee = rows[idx]
    fee_str = f"₹{float(monthly_fee):.2f}"
    print(
        f"{student_id:<5} {str(name):<20} {str(class_name):<12} {fee_str:>12}"
    )
    idx += 1


def view_all_students(config=None, db_name=DB_NAME):
  db_cfg = dict(DB_CONFIG if config is None else config)
  db_cfg["database"] = db_name
  conn = pymysql.connect(**db_cfg)
  try:
    with conn.cursor() as cursor:
      cursor.execute(SELECT_ALL_STUDENTS_SQL)
      rows = cursor.fetchall()
  finally:
    conn.close()

  print_student_rows(rows)
  return rows


def search_by_class(class_name, config=None, db_name=DB_NAME):
  clean_class = str(class_name).strip()
  db_cfg = dict(DB_CONFIG if config is None else config)
  db_cfg["database"] = db_name
  conn = pymysql.connect(**db_cfg)
  try:
    with conn.cursor() as cursor:
      cursor.execute(SELECT_BY_CLASS_SQL, (clean_class,))
      rows = cursor.fetchall()
  finally:
    conn.close()

  print_student_rows(rows)
  return rows


def prompt_and_add_student(config=None, db_name=DB_NAME):
  name = input("Enter student name: ").strip()
  class_name = input("Enter class name (e.g., Class 8): ").strip()
  raw_fee = input("Enter monthly fee (₹): ").strip()
  try:
    monthly_fee = float(raw_fee)
  except ValueError:
    print("Invalid monthly fee. Please enter a numeric amount.")
    return
  add_student(name, class_name, monthly_fee, config=config, db_name=db_name)


def menu_loop(config=None, db_name=DB_NAME, preset_steps=None):
  step = 0
  while True:
    print("\n--- Tuition Fee Menu ---")
    print("1. Add student")
    print("2. View all students")
    print("3. Search by class")
    print("0. Exit")

    if preset_steps is not None:
      if step < len(preset_steps):
        item = preset_steps[step]
        step += 1
        choice = item[0]
      else:
        choice = "0"
      print(f"Choose an option: {choice}")
    else:
      choice = input("Choose an option: ").strip()

    if choice == "1":
      prompt_and_add_student(config=config, db_name=db_name)
    elif choice == "2":
      view_all_students(config=config, db_name=db_name)
    elif choice == "3":
      if preset_steps is not None and len(item) > 1:
        class_query = item[1]
        print(f"Enter class name to search: {class_query}")
      else:
        class_query = input("Enter class name to search: ").strip()
      search_by_class(class_query, config=config, db_name=db_name)
    elif choice == "0":
      print("Exiting...")
      break
    else:
      print("Invalid choice. Enter 1, 2, 3, or 0.")


def main():
  init_database()
  idx = 0
  while idx < len(SAMPLE_STUDENTS):
    student_name, student_class, fee = SAMPLE_STUDENTS[idx]
    add_student(student_name, student_class, fee)
    idx += 1
  menu_loop()


if __name__ == "__main__":
  main()