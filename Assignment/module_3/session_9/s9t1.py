# format_checker.py
import re

PIN_PATTERN = re.compile(r"^[1-9][0-9]{5}\Z")


def is_valid_pin(text):
  if not isinstance(text, str):
    return False
  return PIN_PATTERN.match(text) is not None


def main():
  test_cases = [
      ("380015", True),
      ("110001", True),
      ("056001", False),
      ("38001", False),
      ("3800155", False),
      ("38O015", False),
  ]

  idx = 0
  while idx < len(test_cases):
    sample, expected = test_cases[idx]
    result = is_valid_pin(sample)
    status = "VALID" if result else "INVALID"
    print(
        f"Input: {sample!r:9} -> {status:7} (expected: {expected}, actual:"
        f" {result})"
    )
    idx += 1


if __name__ == "__main__":
  main()