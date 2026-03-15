import random

choices = ["stone", "paper", "scissors"]

print("Welcome to Stone Paper Scissors Game!")

user_score = 0
computer_score = 0

while True:
    user = input("\nEnter stone, paper, or scissors (or 'quit' to stop): ").lower()

    if user == "quit":
        break

    if user not in choices:
        print("Invalid choice. Try again.")
        continue

    computer = random.choice(choices)

    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")

    elif (user == "stone" and computer == "scissors") or          (user == "paper" and computer == "stone") or          (user == "scissors" and computer == "paper"):
        print("You win!")
        user_score += 1

    else:
        print("Computer wins!")
        computer_score += 1

    print("Score -> You:", user_score, "Computer:", computer_score)

print("\nFinal Score")
print("You:", user_score)
print("Computer:", computer_score)
print("Thanks for playing!")
