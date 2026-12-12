# emi_calculator.py
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REPORT_FILE = os.path.join(BASE_DIR, "emi_report.txt")


def calculate_emi(principal, annual_rate, months):
  principal = float(principal)
  annual_rate = float(annual_rate)
  months = int(months)

  if months <= 0:
    return 0.0

  r = annual_rate / 12.0 / 100.0
  factor = (1.0 + r) ** months
  emi = principal * r * factor / (factor - 1.0)
  return emi


def prompt_inputs():
  while True:
    try:
      principal = float(input("Enter principal amount (₹): ").strip())
      annual_rate = float(input("Enter annual interest rate (%): ").strip())
      months = int(input("Enter tenure in months: ").strip())

      if principal <= 0 or annual_rate < 0 or months <= 0:
        print(
            "Please enter positive values for principal and months, and a"
            " non-negative interest rate."
        )
        continue

      return principal, annual_rate, months
    except ValueError:
      print(
          "Invalid number entered. Please enter valid numeric values (for"
          " example: 500000, 9.5, 60)."
      )


def open_batch_file():
  while True:
    filename = input("Enter batch file name: ").strip()
    filepath = filename
    if not os.path.isabs(filepath) and not os.path.exists(filepath):
      candidate = os.path.join(BASE_DIR, filename)
      if os.path.exists(candidate):
        filepath = candidate

    try:
      f = open(filepath, "r", encoding="utf-8")
      return f
    except FileNotFoundError:
      print(
          f"File '{filename}' not found. Please check the file name and try"
          " again."
      )


def process_batch(report_path=DEFAULT_REPORT_FILE):
  print("--- Batch EMI Processing ---")
  f = open_batch_file()
  report = open(report_path, "w", encoding="utf-8")
  line_num = 0

  while True:
    raw_line = f.readline()
    if raw_line == "":
      break
    line_num += 1
    line = raw_line.strip()
    if line == "":
      continue

    try:
      parts = line.split(",")
      name = parts[0].strip()
      principal = float(parts[1].strip())
      annual_rate = float(parts[2].strip())
      months = int(parts[3].strip())

      emi = calculate_emi(principal, annual_rate, months)
      result_line = f"Line {line_num} ({name}): EMI = ₹{emi:.2f}"
    except ValueError as err:
      result_line = f"Line {line_num} ({line}): Invalid number format ({err})."
    except ZeroDivisionError:
      result_line = (
          f"Line {line_num} ({line}): Cannot compute EMI when rate is 0%"
          " ((1+r)**n - 1 is 0)."
      )
    except IndexError:
      result_line = (
          f"Line {line_num} ({line}): Missing required field(s) (expected"
          " Name,Principal,Rate,Months)."
      )

    print(result_line)
    report.write(result_line + "\n")

  f.close()
  report.close()
  print(f"Report written to {os.path.basename(report_path)}")


def main():
  process_batch()

  print("\n--- Interactive EMI Calculator ---")
  principal, annual_rate, months = prompt_inputs()

  emi = calculate_emi(principal, annual_rate, months)
  total_payable = emi * months
  total_interest = total_payable - principal

  print(f"Monthly EMI: ₹{emi:.2f}")
  print(f"Total Payable: ₹{total_payable:.2f}")
  print(f"Total Interest: ₹{total_interest:.2f}")


if __name__ == "__main__":
  main()