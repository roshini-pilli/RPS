import tkinter as tk
import random

# Choices and emojis
choices = ["Rock", "Paper", "Scissors"]
emojis = {
    "Rock": "👊",
    "Paper": "✋",
    "Scissors": "✌️"
}

def play(user_choice):
    computer_choice = random.choice(choices)

    # Display hands
    player_hand.config(text=emojis[user_choice])
    computer_hand.config(text=emojis[computer_choice])

    # Determine result
    if user_choice == computer_choice:
        result.config(text="IT'S A DRAW!", fg="blue")
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result.config(text="YOU WIN!", fg="green")
    else:
        result.config(text="YOU LOSE!", fg="red")

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("800x500")

# Heading
title = tk.Label(root, text="Choose Your Move", font=("Arial", 24, "bold"))
title.pack(pady=20)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack()

tk.Button(
    button_frame,
    text="👊",
    font=("Arial", 30),
    width=4,
    command=lambda: play("Rock")
).pack(side=tk.LEFT, padx=20)

tk.Button(
    button_frame,
    text="✋",
    font=("Arial", 30),
    width=4,
    command=lambda: play("Paper")
).pack(side=tk.LEFT, padx=20)

tk.Button(
    button_frame,
    text="✌️",
    font=("Arial", 30),
    width=4,
    command=lambda: play("Scissors")
).pack(side=tk.LEFT, padx=20)

# Hands display
hands_frame = tk.Frame(root)
hands_frame.pack(pady=40)

player_hand = tk.Label(hands_frame, text="❔", font=("Arial", 120))
player_hand.pack(side=tk.LEFT, padx=80)

computer_hand = tk.Label(hands_frame, text="❔", font=("Arial", 120))
computer_hand.pack(side=tk.RIGHT, padx=80)

# Labels
tk.Label(root, text="You                    Computer",
         font=("Arial", 16)).pack()

# Result
result = tk.Label(root, text="Make Your Move!",
                  font=("Arial", 32, "bold"))
result.pack(pady=30)

root.mainloop()