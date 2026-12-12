# log_viewer.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LOG_10 = os.path.join(BASE_DIR, "issue_log_10.txt")
DEFAULT_LOG_2 = os.path.join(BASE_DIR, "issue_log_2.txt")


def build_index(log_file):
  f = open(log_file, "r", encoding="utf-8")
  line_num = 1
  line_index = []

  while True:
    pos = f.tell()
    line = f.readline()
    if line == "":
      break
    line_index.append((line_num, pos))
    line_num += 1

  f.close()
  return line_index


def show_all(log_file):
  f = open(log_file, "r", encoding="utf-8")
  line_num = 1
  line_index = []

  print(f"\n--- All Entries ({os.path.basename(log_file)}) ---")
  while True:
    pos = f.tell()
    line = f.readline()
    if line == "":
      break
    line_index.append((line_num, pos))
    print(f"{line_num}: {line.rstrip()}")
    line_num += 1

  f.close()
  print("line_index:", line_index)
  return line_index


def jump_to_line(line_index, target_line, log_file):
  found_pos = None
  idx = 0
  while idx < len(line_index):
    num, pos = line_index[idx]
    if num == target_line:
      found_pos = pos
      break
    idx += 1

  if found_pos is None:
    print("No such line")
    return

  f = open(log_file, "r", encoding="utf-8")
  f.seek(found_pos)
  line = f.readline()
  f.close()

  if line == "":
    print("No such line")
  else:
    print(f"Line {target_line}: {line.rstrip()}")


def show_last_three(line_index, log_file):
  recent_slice = line_index[-3:]
  print(f"\n--- Last 3 Entries ({os.path.basename(log_file)}) ---")
  if len(recent_slice) == 0:
    print("Log is empty")
    return

  start_line_num, start_pos = recent_slice[0]
  f = open(log_file, "r", encoding="utf-8")
  f.seek(start_pos)
  curr_line_num = start_line_num

  while True:
    line = f.readline()
    if line == "":
      break
    print(f"{curr_line_num}: {line.rstrip()}")
    curr_line_num += 1

  f.close()


def run_menu(log_file, inputs=None):
  line_index = build_index(log_file)
  step = 0

  while True:
    print("\n--- Library Log Viewer Menu ---")
    print("A show all")
    print("J jump to a line")
    print("R show the last 3 entries")
    print("Q quit")

    if inputs is not None:
      if step >= len(inputs):
        choice = "Q"
      else:
        choice = inputs[step]
        step += 1
      print(f"Choose an option (A/J/R/Q): {choice}")
    else:
      choice = input("Choose an option (A/J/R/Q): ").strip()

    choice_upper = choice.strip().upper()

    if choice_upper == "A":
      line_index = show_all(log_file)
    elif choice_upper == "J":
      if inputs is not None:
        raw_num = inputs[step]
        step += 1
        print(f"Enter line number: {raw_num}")
      else:
        raw_num = input("Enter line number: ").strip()

      if raw_num.isdigit():
        jump_to_line(line_index, int(raw_num), log_file)
      else:
        print("No such line")
    elif choice_upper == "R":
      line_index = build_index(log_file)
      show_last_three(line_index, log_file)
    elif choice_upper == "Q":
      print("Quitting...")
      break
    else:
      print("Invalid option. Choose A, J, R, or Q.")


def main():
  if os.path.exists(DEFAULT_LOG_10):
    print("========================================")
    print("TESTING WITH 10-LINE LOG")
    print("========================================")
    run_menu(DEFAULT_LOG_10, inputs=["A", "J", "7", "J", "25", "R", "Q"])

  if os.path.exists(DEFAULT_LOG_2):
    print("\n========================================")
    print("TESTING WITH 2-LINE LOG")
    print("========================================")
    run_menu(DEFAULT_LOG_2, inputs=["A", "J", "2", "R", "Q"])


if __name__ == "__main__":
  main()