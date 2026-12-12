# log_viewer.py


def view_log(filename="issue_log.txt"):
  f = open(filename, "r", encoding="utf-8")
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


def main():
  view_log()


if __name__ == "__main__":
  main()