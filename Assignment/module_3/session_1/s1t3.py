def write_summary(register=None, filename="payments.txt", out_file="summary.txt"):
  month_totals = {}

  if register is not None:
    for wing_name, flats in register.items():
      for flat_num, details in flats.items():
        if "payments" in details:
          for month, amount in details["payments"].items():
            if month not in month_totals:
              month_totals[month] = 0
            month_totals[month] += int(amount)
  else:
    f = open(filename, "r", encoding="utf-8")
    text = f.read()
    f.close()
    for line in text.split("\n"):
      cleaned = line.strip()
      if cleaned:
        parts = cleaned.split("|")
        if len(parts) == 4:
          month = parts[2].strip()
          amt = int(parts[3].strip())
          if month not in month_totals:
            month_totals[month] = 0
          month_totals[month] += amt

  out = open(out_file, "w", encoding="utf-8")
  for month, total in month_totals.items():
    out.write(f"{month}: ₹{total}\n")
  out.close()