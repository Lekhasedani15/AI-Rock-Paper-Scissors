import tkinter as tk
import random
from collections import Counter
from datetime import datetime

# Choices
OPTIONS = ['rock', 'paper', 'scissors']

# Game data
user_score = 0
computer_score = 0
user_moves = []
difficulty = "Medium"


# 🧠 AI Logic
def get_ai_choice():
    if difficulty == "Easy":
        return random.choice(OPTIONS)

    if difficulty == "Medium":
        if random.random() < 0.5:
            return random.choice(OPTIONS)

    if not user_moves:
        return random.choice(OPTIONS)

    most_common = Counter(user_moves).most_common(1)[0][0]

    if most_common == 'rock':
        return 'paper'
    elif most_common == 'paper':
        return 'scissors'
    else:
        return 'rock'


# 🏆 Winner Logic
def decide_winner(user, computer):
    if user == computer:
        return "Tie 🤝"
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissors' and computer == 'paper'):
        return "You Win 🎉"
    else:
        return "Computer Wins 💻"


# 📊 Save History (FIXED encoding)
def save_history(user, computer, result):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | You: {user} | AI: {computer} | Result: {result}\n")


# 🎮 Play Game
def play(user_choice):
    global user_score, computer_score

    user_moves.append(user_choice)

    computer_choice = get_ai_choice()
    result = decide_winner(user_choice, computer_choice)

    if "You Win" in result:
        user_score += 1
    elif "Computer Wins" in result:
        computer_score += 1

    save_history(user_choice, computer_choice, result)

    result_label.config(
        text=f"You: {user_choice}  |  AI: {computer_choice}\n\n{result}"
    )

    score_label.config(
        text=f"Score → You: {user_score} | AI: {computer_score}"
    )


# 🔄 Reset Game
def reset_game():
    global user_score, computer_score, user_moves
    user_score = 0
    computer_score = 0
    user_moves = []

    result_label.config(text="Game Reset! 🚀")
    score_label.config(text="Score → You: 0 | AI: 0")


# 🎯 Difficulty Change
def set_difficulty(level):
    global difficulty
    difficulty = level
    diff_label.config(text=f"Difficulty: {difficulty}")


# 🎨 GUI Setup
root = tk.Tk()
root.title("🔥 AI Rock Paper Scissors")
root.geometry("450x500")
root.configure(bg="#1e1e1e")

# Title
title = tk.Label(root, text="Rock Paper Scissors AI", font=("Arial", 16, "bold"),
                 fg="white", bg="#1e1e1e")
title.pack(pady=10)

# Difficulty Label
diff_label = tk.Label(root, text=f"Difficulty: {difficulty}",
                      fg="yellow", bg="#1e1e1e")
diff_label.pack()

# Difficulty Buttons
diff_frame = tk.Frame(root, bg="#1e1e1e")
diff_frame.pack(pady=5)

tk.Button(diff_frame, text="Easy", width=8,
          command=lambda: set_difficulty("Easy")).grid(row=0, column=0, padx=5)

tk.Button(diff_frame, text="Medium", width=8,
          command=lambda: set_difficulty("Medium")).grid(row=0, column=1, padx=5)

tk.Button(diff_frame, text="Hard", width=8,
          command=lambda: set_difficulty("Hard")).grid(row=0, column=2, padx=5)

# Game Buttons
btn_frame = tk.Frame(root, bg="#1e1e1e")
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="🪨 Rock", width=12,
          command=lambda: play('rock')).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="📄 Paper", width=12,
          command=lambda: play('paper')).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="✂️ Scissors", width=12,
          command=lambda: play('scissors')).grid(row=0, column=2, padx=5)

# Result
result_label = tk.Label(root, text="Make your move!",
                        font=("Arial", 12), fg="white", bg="#1e1e1e")
result_label.pack(pady=20)

# Score
score_label = tk.Label(root, text="Score → You: 0 | AI: 0",
                       font=("Arial", 12, "bold"),
                       fg="lightgreen", bg="#1e1e1e")
score_label.pack(pady=10)

# Reset Button
tk.Button(root, text="🔄 Reset Game", width=15,
          command=reset_game).pack(pady=10)

# Footer
footer = tk.Label(root, text="AI adapts to your moves 🧠",
                  fg="gray", bg="#1e1e1e")
footer.pack(side="bottom", pady=5)

# Run App
root.mainloop()