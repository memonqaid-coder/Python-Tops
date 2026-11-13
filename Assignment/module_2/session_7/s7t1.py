feedback = (
    "the annual college cultural fest was absolutely fantastic with incredible music performances"
    " and stunning art exhibitions throughout the entire campus but the food court queues were far"
    " too long and frustratingly slow during peak evening hours while the gaming zone setup exceeded"
    " everyone expectations with amazingly immersive virtual reality attractions and remarkably"
    " friendly volunteers guiding every single visitor around the crowded auditorium areas"
    " seamlessly ensuring a memorable experience for students and faculty members alike"
)

char_freq = {}

for ch in feedback:
  if ch.isalpha():
    if ch in char_freq:
      char_freq[ch] += 1
    else:
      char_freq[ch] = 1

print("--- Character Frequency (Alphabetical Order) ---")
for letter in sorted(char_freq.keys()):
  print(f"{letter}: {char_freq[letter]}")