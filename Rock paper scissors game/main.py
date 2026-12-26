import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("500x550")
root.configure(bg="#202040")

# Score
player_score = 0
computer_score = 0

# Heading
title = tk.Label(
    root,
    text="ROCK PAPER SCISSORS",
    font=("Arial", 22, "bold"),
    bg="#202040",
    fg="white"
)
title.pack(pady=20)

# Result
result = tk.Label(
    root,
    text="Choose Your Move!",
    font=("Arial", 18, "bold"),
    bg="#202040",
    fg="yellow"
)
result.pack(pady=20)

# Computer choice
computer_label = tk.Label(
    root,
    text="Computer: ?",
    font=("Arial", 16),
    bg="#202040",
    fg="white"
)
computer_label.pack(pady=10)

# Score
score_label = tk.Label(
    root,
    text="Player: 0   Computer: 0",
    font=("Arial", 16, "bold"),
    bg="#202040",
    fg="lightgreen"
)
score_label.pack(pady=20)

# Game function
def play(player):

    global player_score, computer_score

    choices = ["Rock", "Paper", "Scissors"]
    computer = random.choice(choices)

    computer_label.config(text="Computer: " + computer)

    if player == computer:
        result.config(text="It's a Tie!")

    elif (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")
    ):
        result.config(text="You Win!")
        player_score += 1

    else:
        result.config(text="Computer Wins!")
        computer_score += 1

    score_label.config(
        text=f"Player: {player_score}   Computer: {computer_score}"
    )

# Buttons
button_frame = tk.Frame(root, bg="#202040")
button_frame.pack(pady=30)

rock_btn = tk.Button(
    button_frame,
    text="✊ Rock",
    font=("Arial", 16, "bold"),
    command=lambda: play("Rock"),
    width=10
)
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(
    button_frame,
    text="✋ Paper",
    font=("Arial", 16, "bold"),
    command=lambda: play("Paper"),
    width=10
)
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(
    button_frame,
    text="✌️ Scissors",
    font=("Arial", 16, "bold"),
    command=lambda: play("Scissors"),
    width=10
)
scissors_btn.grid(row=1, column=0, columnspan=2, pady=15)

# Reset function
def reset():
    global player_score, computer_score

    player_score = 0
    computer_score = 0

    result.config(text="Choose Your Move!")
    computer_label.config(text="Computer: ?")
    score_label.config(text="Player: 0   Computer: 0")

reset_btn = tk.Button(
    root,
    text="RESET GAME",
    font=("Arial", 14, "bold"),
    command=reset
)
reset_btn.pack(pady=15)

root.mainloop()