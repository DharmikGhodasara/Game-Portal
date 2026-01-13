import os
import random

def roll_dice():
    return random.randint(1, 6)

def play_game():
    balance = 1000  
    os.system('cls' if os.name == 'nt' else 'clear')  
    print("\nWelcome to the Dice Rolling \n")
    print(f"Your starting balance is {balance}")

    while balance > 0:
        try:
            bet = int(input(f"Enter your bet amount (Current Balance: {balance}): "))
            if bet <= 0 or bet > balance:
                print("Invalid bet amount")
                continue

            guess = int(input("Guess the dice roll (1-6): "))
            if guess < 1 or guess > 6:
                print("Invalid guess.\n")
                continue

            print("\nRolling the dice...")
            result = roll_dice()
            print(f"You rolled a {result}")

            if guess == result:
                winnings = bet * 3
                balance += winnings
                print(f"\nCongratulations You won {winnings}!")
            else:
                balance -= bet
                print(f"\nSorry, you lost {bet}. Better luck next time!")
            
            input("Press 'Enter' for continue ")
            os.system('cls' if os.name == 'nt' else 'clear')  
            print(f"Current balance: {balance}\n")

            if balance == 0:
                print("You have no money Game over\n")
                break

            play_again = input("Do you want to roll again? (yes/no): ").lower()
            if play_again != "yes":
                print("Thanks for playing \n")
                break
        except Exception as e:
            print("Error :",e)

# play_game()