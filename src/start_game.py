import random

import readchar


def welcome_user():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100. \n")

    print("Please select the difficulty level:")
    print("1. Easy (10 chances)")
    print("2. Medium (5 chances)")
    print("3. Hard (3 chances) \n")


def select_difficulty(difficulty_choice):
    if difficulty_choice == "1":
        print("Great! You have selected the Easy difficulty level.")
        print(f"You have {10} chances to guess the correct number.")
        print("Let's start the game! \n")
        start_game(10)
    elif difficulty_choice == "2":
        print("Great! You have selected the Medium difficulty level.")
        print(f"You have {5} chances to guess the correct number.")
        print("Let's start the game! \n")
        start_game(5)
    elif difficulty_choice == "3":
        print("Great! You have selected the Hard difficulty level.")
        print(f"You have {3} chances to guess the correct number.")
        print("Let's start the game! \n")
        start_game(3)
    else:
        print("Invalid choice. Please select a valid difficulty level.")
        return None


def start_game(chances):
    attempts = chances
    chances_used = 0
    number_to_guess = random.randint(1, 100)

    while True:
        user_guess = int(input("Enter your guess: ").strip().lower())

        if user_guess > number_to_guess:
            attempts -= 1
            chances_used += 1
            print(f"Incorrect! The number is less than {user_guess}")
            if attempts == 0:
                print("You've used all your chances. You lost.")
                print("Play again? (Y/N)")

                while True:
                    key = readchar.readkey().lower()
                    if key == "y":
                        # start a new game
                        welcome_user()
                        choice = input("Enter your choice: ").strip()
                        select_difficulty(choice)
                    elif key == "n":
                        # exit the game
                        print("Thanks for playing.")
                        break
                break
        elif user_guess < number_to_guess:
            attempts -= 1
            chances_used += 1
            print(f"Incorrect! The number is greater than {user_guess}")
            if attempts == 0:
                print("You've used all your chances. You lost.")

                print("Play again? (Y/N)")

                while True:
                    key = readchar.readkey().lower()
                    if key == "y":
                        # start a new game
                        welcome_user()
                        choice = input("Enter your choice: ").strip()
                        select_difficulty(choice)
                    elif key == "n":
                        # exit the game
                        print("Thanks for playing.")
                        break
                break
        else:
            print(
                f"Congratulations! You guessed the correct number in {chances_used} attempts"
            )
            print("Play again? (Y/N)")

            while True:
                key = readchar.readkey().lower()
                if key == "y":
                    # start a new game
                    welcome_user()
                    choice = input("Enter your choice: ").strip()
                    select_difficulty(choice)
                elif key == "n":
                    # exit the game
                    print("Thanks for playing.")
                    break
            break
