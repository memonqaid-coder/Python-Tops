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


def build_quiz_window(questions=QUESTIONS, question_index=0):
  root = tk.Tk()
  root.title("Indian Geography Quiz")
  root.geometry("450x350")
  root.resizable(False, False)

  root.columnconfigure(0, weight=1, uniform="quiz_col")
  root.columnconfigure(1, weight=1, uniform="quiz_col")

  current_q = questions[question_index]

  heading_label = tk.Label(
      root,
      text="Indian Geography Quiz",
      font=("Arial", 16, "bold"),
      pady=12,
  )
  heading_label.grid(row=0, column=0, columnspan=2, sticky="ew", padx=15)

  question_label = tk.Label(
      root,
      text=f"Q{question_index + 1}. {current_q['question']}",
      font=("Arial", 11),
      justify="left",
      anchor="w",
      wraplength=410,
  )
  question_label.grid(
      row=1, column=0, columnspan=2, sticky="ew", padx=20, pady=(4, 14)
  )

  result_label = tk.Label(
      root,
      text="",
      font=("Arial", 12, "bold"),
  )

  def check(selected_option):
    if selected_option == current_q["answer"]:
      result_label.config(text="Correct!", fg="green")
    else:
      result_label.config(text="Wrong!", fg="red")

  option_positions = [
      (2, 0),
      (2, 1),
      (3, 0),
      (3, 1),
  ]

  idx = 0
  while idx < len(current_q["options"]):
    option = current_q["options"][idx]
    row_idx, col_idx = option_positions[idx]
    btn = tk.Button(
        root,
        text=option,
        font=("Arial", 10),
        command=lambda choice=option: check(choice),
    )
    btn.grid(
        row=row_idx, column=col_idx, sticky="nsew", padx=12, pady=8, ipady=8
    )
    idx += 1

  result_label.grid(row=4, column=0, columnspan=2, sticky="ew", padx=20, pady=16)

  return root


def main():
  root = build_quiz_window()
  root.mainloop()


if __name__ == "__main__":
  main()