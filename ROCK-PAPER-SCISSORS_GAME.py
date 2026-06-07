# PYTHON PROGRAMMING

# Password Generator in Python

import random

print(":::::TASK 3:::::")
print("==== ROCK PAPER SCISSORS GAME ====")

# Options
options = ["rock", "paper", "scissors"]

# User choice
user_choice = input("Enter rock, paper, or scissors: ").lower()

# Computer choice
computer_choice = random.choice(options)

print("You chose:", user_choice)
print("Computer chose:", computer_choice)

# Determine winner
if user_choice == computer_choice:
    print("It's a Tie!")

elif (
    (user_choice == "rock" and computer_choice == "scissors") or
    (user_choice == "paper" and computer_choice == "rock") or
    (user_choice == "scissors" and computer_choice == "paper")
):
    print("You Win!")

elif user_choice in options:
    print("Computer Wins!")

else:
    print("Invalid Choice!")