# log_viewer.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "issue_log.txt")


def view_log(log_file=LOG_FILE):
  f = open(log_file, "r", encoding="utf-8")
  line_num = 1
  line_index = []

  while True:
    pos = f.tell()
    line = f.readline()
    if line == "":
      break
    line_index.append((line_num, pos))
    print(f"{line_num}: {line.rstrip()}")
    line_num += 1

  f.close()
  print("\nline_index:", line_index)
  return line_index


def lookup_line(line_index, target_line, log_file=LOG_FILE):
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


def main():
  line_index = view_log()

  test_targets = [1, 7, 10, 25]
  t_idx = 0
  while t_idx < len(test_targets):
    target = test_targets[t_idx]
    print(f"\nEnter line number to lookup: {target}")
    lookup_line(line_index, target)
    t_idx += 1


if __name__ == "__main__":
  main()