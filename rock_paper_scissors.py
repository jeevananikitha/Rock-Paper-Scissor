import tkinter as tk
import random

# Initialize scores
user_wins = 0
computer_wins = 0
options = ["rock", "paper", "scissors"]

# Game logic
def play(user_choice):
    global user_wins, computer_wins

    computer_choice = random.choice(options)
    computer_label.config(text=f"Computer chose: {computer_choice.capitalize()}")

    if user_choice == computer_choice:
        result_label.config(text="It's a Tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        result_label.config(text="You Win!")
        user_wins += 1
    else:
        result_label.config(text="You Lose!")
        computer_wins += 1

    score_label.config(
        text=f"You: {user_wins}   Computer: {computer_wins}"
    )

# Create window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x350")

# Heading
title = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Computer choice
computer_label = tk.Label(root, text="Computer chose: ", font=("Arial", 12))
computer_label.pack(pady=5)

# Result
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=10)

# Score
score_label = tk.Label(root, text="You: 0   Computer: 0", font=("Arial", 12))
score_label.pack(pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("rock"))
paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("paper"))
scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("scissors"))

rock_btn.grid(row=0, column=0, padx=5)
paper_btn.grid(row=0, column=1, padx=5)
scissors_btn.grid(row=0, column=2, padx=5)

# Quit button
quit_btn = tk.Button(root, text="Quit", width=10, command=root.quit)
quit_btn.pack(pady=10)

# Run app
root.mainloop()
