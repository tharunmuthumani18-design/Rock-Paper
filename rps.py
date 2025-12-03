import random
import time

def display_menu():
    print("====================================")
    print("     ROCK - PAPER - SCISSORS GAME   ")
    print("====================================")
    print("1. Play Game")
    print("2. View Rules")
    print("3. Exit")
    print("====================================")

def show_rules():
    print("\n--------- GAME RULES ---------")
    print("➤ Rock vs Scissors → Rock Wins")
    print("➤ Scissors vs Paper → Scissors Wins")
    print("➤ Paper vs Rock → Paper Wins")
    print("------------------------------\n")

def get_user_choice():
    print("\nChoose your option:")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")
    
    choice = input("Enter (1/2/3): ")
    options = {"1": "rock", "2": "paper", "3": "scissors"}
    
    return options.get(choice, None)

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(user, computer):
    if user == computer:
        return "draw"

    if (user == "rock" and computer == "scissors") or \
       (user == "scissors" and computer == "paper") or \
       (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

def play_game():
    user_choice = get_user_choice()

    if user_choice is None:
        print("Invalid option! Try again.")
        return

    print(f"\nYou chose: {user_choice.capitalize()}")
    time.sleep(0.5)

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice.capitalize()}")
    time.sleep(0.5)

    result = determine_winner(user_choice, computer_choice)

    if result == "draw":
        print("\nResult: It's a DRAW! 😐")
    elif result == "user":
        print("\nResult: YOU WIN! 🎉")
    else:
        print("\nResult: COMPUTER WINS! 🤖")

def main():
    while True:
        display_menu()
        choice = input("Select an option: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            show_rules()
        elif choice == "3":
            print("Exiting game... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

# Run the game
if __name__ == "__main__":
    main()
