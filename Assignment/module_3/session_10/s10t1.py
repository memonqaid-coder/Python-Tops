# quiz_app.py
import tkinter as tk

QUESTIONS = [
    {
        "question": "Which Indian state has the longest coastline?",
        "options": ["Maharashtra", "Gujarat", "Tamil Nadu", "Andhra Pradesh"],
        "answer": "Gujarat",
    },
    {
        "question": "Which river is known as the Tsangpo before entering India?",
        "options": ["Ganga", "Yamuna", "Brahmaputra", "Godavari"],
        "answer": "Brahmaputra",
    },
    {
        "question": "Which mountain pass connects Srinagar to Leh?",
        "options": ["Nathu La", "Rohtang Pass", "Zoji La", "Lipulekh Pass"],
        "answer": "Zoji La",
    },
    {
        "question": "Which biosphere reserve lies in the Rann of Kutch region?",
        "options": ["Sundarbans", "Nanda Devi", "Kachchh", "Nilgiri"],
        "answer": "Kachchh",
    },
    {
        "question": "Which Indian state shares its international border with both Nepal and Bhutan?",
        "options": ["Sikkim", "Arunachal Pradesh", "Meghalaya", "Tripura"],
        "answer": "Sikkim",
    },
]


def build_quiz_window():
  root = tk.Tk()
  root.title("Indian Geography Quiz")
  root.geometry("450x350")
  root.resizable(False, False)

  heading_label = tk.Label(
      root,
      text="Indian Geography Quiz",
      font=("Arial", 16, "bold"),
      pady=15,
  )
  heading_label.pack()

  first_q = QUESTIONS[0]
  formatted_options = "\n".join(
      f"{idx + 1}. {opt}" for idx, opt in enumerate(first_q["options"])
  )
  question_label = tk.Label(
      root,
      text=f"Q1. {first_q['question']}\n\n{formatted_options}",
      font=("Arial", 11),
      justify="left",
      wraplength=400,
      padx=20,
      pady=10,
  )
  question_label.pack(anchor="w")

  return root


def main():
  root = build_quiz_window()
  root.mainloop()


if __name__ == "__main__":
  main()