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


def build_quiz_window(questions=QUESTIONS, round_sequences=None):
  root = tk.Tk()
  root.title("Indian Geography Quiz")
  root.geometry("450x350")
  root.resizable(False, False)

  root.columnconfigure(0, weight=1, uniform="quiz_col")
  root.columnconfigure(1, weight=1, uniform="quiz_col")

  state = {
      "index": 0,
      "score": 0,
      "answered": False,
      "round_num": 0,
  }

  heading_label = tk.Label(
      root,
      text="Indian Geography Quiz",
      font=("Arial", 15, "bold"),
      anchor="w",
  )
  heading_label.grid(row=0, column=0, sticky="ew", padx=(16, 8), pady=(12, 8))

  score_label = tk.Label(
      root,
      text="Score: 0",
      font=("Arial", 12, "bold"),
      anchor="e",
  )
  score_label.grid(row=0, column=1, sticky="ew", padx=(8, 16), pady=(12, 8))

  question_label = tk.Label(
      root,
      text="",
      font=("Arial", 11),
      justify="left",
      anchor="w",
      wraplength=410,
  )
  question_label.grid(
      row=1, column=0, columnspan=2, sticky="ew", padx=16, pady=(4, 10)
  )

  result_label = tk.Label(
      root,
      text="",
      font=("Arial", 11, "bold"),
      anchor="w",
  )

  summary_label = tk.Label(
      root,
      text="",
      font=("Arial", 13, "bold"),
      anchor="center",
  )

  option_buttons = []
  option_positions = [
      (2, 0),
      (2, 1),
      (3, 0),
      (3, 1),
  ]

  def show_option_grid():
    summary_label.grid_remove()
    restart_button.grid_remove()

    idx = 0
    while idx < len(option_buttons):
      row_idx, col_idx = option_positions[idx]
      option_buttons[idx].grid(
          row=row_idx, column=col_idx, sticky="nsew", padx=12, pady=6, ipady=6
      )
      option_buttons[idx].config(state="normal")
      idx += 1

    next_button.grid(row=4, column=1, sticky="e", padx=(8, 16), pady=12, ipadx=12)
    next_button.config(state="normal")

  def show_summary():
    idx = 0
    while idx < len(option_buttons):
      option_buttons[idx].config(state="disabled")
      option_buttons[idx].grid_remove()
      idx += 1

    next_button.config(state="disabled")
    next_button.grid_remove()

    question_label.config(text="Round Complete!")
    result_label.config(text="")
    summary_label.config(text=f"Your score: {state['score']}/{len(questions)}")
    summary_label.grid(
        row=2, column=0, columnspan=2, sticky="ew", padx=16, pady=(20, 10)
    )
    restart_button.grid(
        row=3, column=0, columnspan=2, pady=12, ipadx=16, ipady=6
    )

  def load_question():
    q_idx = state["index"]
    current_q = questions[q_idx]
    state["answered"] = False
    question_label.config(text=f"Q{q_idx + 1}. {current_q['question']}")
    result_label.config(text="", fg="black")

    b_idx = 0
    while b_idx < len(option_buttons):
      btn = option_buttons[b_idx]
      choice_text = current_q["options"][b_idx]
      btn.config(
          text=choice_text,
          state="normal",
          command=lambda opt=choice_text: check(opt),
      )
      b_idx += 1

  def check(selected_option):
    if state["answered"]:
      return
    state["answered"] = True
    current_q = questions[state["index"]]
    if selected_option == current_q["answer"]:
      state["score"] += 1
      score_label.config(text=f"Score: {state['score']}")
      result_label.config(text="Correct!", fg="green")
    else:
      result_label.config(text="Wrong!", fg="red")

    b_idx = 0
    while b_idx < len(option_buttons):
      option_buttons[b_idx].config(state="disabled")
      b_idx += 1

  def next_question():
    if state["index"] + 1 < len(questions):
      state["index"] += 1
      load_question()
    else:
      show_summary()

  def restart_quiz():
    state["index"] = 0
    state["score"] = 0
    state["answered"] = False
    state["round_num"] += 1
    score_label.config(text="Score: 0")
    show_option_grid()
    load_question()

  idx = 0
  while idx < 4:
    row_idx, col_idx = option_positions[idx]
    btn = tk.Button(
        root,
        text="",
        font=("Arial", 10),
    )
    btn.grid(
        row=row_idx, column=col_idx, sticky="nsew", padx=12, pady=6, ipady=6
    )
    option_buttons.append(btn)
    idx += 1

  result_label.grid(row=4, column=0, sticky="ew", padx=(16, 8), pady=12)

  next_button = tk.Button(
      root,
      text="Next",
      font=("Arial", 10, "bold"),
      command=next_question,
  )
  next_button.grid(row=4, column=1, sticky="e", padx=(8, 16), pady=12, ipadx=12)

  restart_button = tk.Button(
      root,
      text="Restart",
      font=("Arial", 11, "bold"),
      command=restart_quiz,
  )

  load_question()

  if round_sequences:
    r_idx = 0
    while r_idx < len(round_sequences):
      player_label, picks = round_sequences[r_idx]
      p_idx = 0
      while p_idx < len(picks):
        chosen = picks[p_idx]
        for b in option_buttons:
          if b.props.get("text") == chosen:
            b.props["command"]()
            break
        next_button.props["command"]()
        p_idx += 1
      print(f"{player_label} -> {summary_label.props.get('text')}")
      if r_idx + 1 < len(round_sequences):
        restart_button.props["command"]()
      r_idx += 1

  return root


def main():
  root = build_quiz_window()
  root.mainloop()


if __name__ == "__main__":
  main()