import random

print("=== Rock-Paper-Scissors Game ===")

# Score tracking
user_score = 0
computer_score = 0

# Choices
choices = ["rock", "paper", "scissors"]

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

while True:
    # User input
    user_choice = input("\nEnter your choice (rock/paper/scissors): ").lower()
    if user_choice not in choices:
        print("Invalid choice! Please try again.")
        continue

    # Computer choice
    computer_choice = random.choice(choices)
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Determine winner
    winner = determine_winner(user_choice, computer_choice)
    if winner == "tie":
        print("It's a tie!")
    elif winner == "user":
        print("You win this round!")
        user_score += 1
    else:
        print("Computer wins this round!")
        computer_score += 1

    # Show scores
    print(f"Score -> You: {user_score} | Computer: {computer_score}")

    # Play again option
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("\nFinal Score:")
        print(f"You: {user_score} | Computer: {computer_score}")
        print("Thanks for playing! Goodbye 👋")
        break
