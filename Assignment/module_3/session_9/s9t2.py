# format_checker.py
import re

PIN_PATTERN = re.compile(r"^[1-9][0-9]{5}\Z")
MOBILE_PATTERN = re.compile(r"(?<!\d)(?:\+91)?[6-9][0-9]{9}(?!\d)")


def is_valid_pin(text):
  if not isinstance(text, str):
    return False
  return PIN_PATTERN.match(text) is not None


def find_mobile(text):
  if not isinstance(text, str):
    return None
  match = MOBILE_PATTERN.search(text)
  if match is None:
    return None
  return match.group(0)


def main():
  pin_tests = [
      ("380015", True),
      ("110001", True),
      ("056001", False),
      ("38001", False),
      ("3800155", False),
      ("38O015", False),
  ]

  print("--- PIN Tests ---")
  idx = 0
  while idx < len(pin_tests):
    sample, expected = pin_tests[idx]
    result = is_valid_pin(sample)
    status = "VALID" if result else "INVALID"
    print(
        f"Input: {sample!r:9} -> {status:7} (expected: {expected}, actual:"
        f" {result})"
    )
    idx += 1

  mobile_tests = [
      ("Call 9000012345 after 6 pm", "9000012345"),
      ("Reach me on +919000012345", "+919000012345"),
      ("Flat 5000012345", None),
      ("Ring 900001234", None),
  ]

  print("\n--- Mobile Tests ---")
  m_idx = 0
  while m_idx < len(mobile_tests):
    sentence, expected_num = mobile_tests[m_idx]
    found = find_mobile(sentence)
    print(
        f"Sentence: {sentence!r:30} -> {found!r} (expected:"
        f" {expected_num!r})"
    )
    m_idx += 1


if __name__ == "__main__":
  main()