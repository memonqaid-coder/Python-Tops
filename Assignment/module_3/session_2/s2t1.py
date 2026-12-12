def view_log():
  f = open("issue_log.txt", "r", encoding="utf-8")
  line_num = 1
  line_index = []

  while True:
    pos = f.tell()
    line = f.readline()
    if line == "":
      break
    line_index.append((line_num, pos))
    print(f"{line_num}: {line.strip()}")
    line_num += 1

  f.close()
  print("\nline_index:", line_index)


def main():
  view_log()


main()