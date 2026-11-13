feedback = (
    "the annual college cultural fest was absolutely fantastic with incredible music performances"
    " and stunning art exhibitions throughout the entire campus but the food court queues were far"
    " too long and frustratingly slow during peak evening hours while the gaming zone setup exceeded"
    " everyone expectations with amazingly immersive virtual reality attractions and remarkably"
    " friendly volunteers guiding every single visitor around the crowded auditorium areas"
    " seamlessly ensuring a memorable experience for students and faculty members alike fest"
)

cleaned_feedback = (
    feedback.replace(".", "")
    .replace(",", "")
    .replace("!", "")
    .replace("?", "")
)

words_list = cleaned_feedback.split()

word_freq = {}
for word in words_list:
  if word in word_freq:
    word_freq[word] += 1
  else:
    word_freq[word] = 1

print("\n--- Frequent Words (Count >= 2) ---")
for word, count in word_freq.items():
  if count >= 2:
    print(f"{word}: {count}")

stop_words = ["the", "and", "was", "a", "is", "to"]

top_word = None
highest_count = 0

for word, count in word_freq.items():
  if word not in stop_words:
    if count > highest_count:
      highest_count = count
      top_word = word

print("\n--- Top Word ---")
print(f"Top word: '{top_word}' with count {highest_count}")