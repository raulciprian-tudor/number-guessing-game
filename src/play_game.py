from restart_game import restart_game


def play(attempts, chances_used, number_to_guess):
    while True:
        user_guess = int(input("Enter your guess: ").strip().lower())

        if user_guess > number_to_guess:
            attempts -= 1
            chances_used += 1
            print(f"Incorrect! The number is less than {user_guess}")
            if attempts == 0:
                print("You've used all your chances. You lost.")
                restart_game()
                break
        elif user_guess < number_to_guess:
            attempts -= 1
            chances_used += 1
            print(f"Incorrect! The number is greater than {user_guess}")
            if attempts == 0:
                print("You've used all your chances. You lost.")

                restart_game()
                break
        else:
            print(
                f"Congratulations! You guessed the correct number in {chances_used} attempts"
            )
            restart_game()
            break
