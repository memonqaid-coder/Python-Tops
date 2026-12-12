# contact_cleaner.py
from format_checker import find_mobile, is_valid_pin


def is_valid_mobile_field(mobile_field):
  found = find_mobile(mobile_field)
  return found == mobile_field


def clean_contacts(
    input_path="contacts.txt",
    valid_path="valid_contacts.txt",
    rejected_path="rejected_contacts.txt",
):
  valid_lines = []
  rejected_lines = []

  with open(input_path, "r", encoding="utf-8") as infile:
    raw_lines = infile.readlines()

  idx = 0
  while idx < len(raw_lines):
    line = raw_lines[idx].strip()
    idx += 1
    if not line:
      continue

    parts = line.split(",")
    if len(parts) != 3:
      rejected_lines.append(
          f"{line} | Reason: Expected Name,Mobile,PIN format"
      )
      continue

    name = parts[0].strip()
    mobile = parts[1].strip()
    pin = parts[2].strip()
    normalized_line = f"{name},{mobile},{pin}"

    mobile_ok = is_valid_mobile_field(mobile)
    pin_ok = is_valid_pin(pin)

    if mobile_ok and pin_ok:
      valid_lines.append(normalized_line)
    else:
      reasons = []
      if not mobile_ok:
        reasons.append(f"Invalid mobile '{mobile}'")
      if not pin_ok:
        reasons.append(f"Invalid PIN '{pin}'")
      reason_text = "; ".join(reasons)
      rejected_lines.append(f"{normalized_line} | Reason: {reason_text}")

  with open(valid_path, "w", encoding="utf-8") as vfile:
    if valid_lines:
      vfile.write("\n".join(valid_lines) + "\n")
    else:
      vfile.write("")

  with open(rejected_path, "w", encoding="utf-8") as rfile:
    if rejected_lines:
      rfile.write("\n".join(rejected_lines) + "\n")
    else:
      rfile.write("")

  return valid_lines, rejected_lines


def main():
  valid_lines, rejected_lines = clean_contacts()

  print("--- Valid Contacts ---")
  for line in valid_lines:
    print(line)

  print("\n--- Rejected Contacts ---")
  for line in rejected_lines:
    print(line)


if __name__ == "__main__":
  main()