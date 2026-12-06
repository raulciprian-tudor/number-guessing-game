import time

from restart_game import restart_game


def play(attempts, chances_used, number_to_guess):
    while True:
        start_time = time.time()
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
            end_time = time.time()
            print(
                f"Congratulations! You guessed the correct number in {chances_used} attempts."
            )
            print(
                f"You took {end_time - start_time:.2f} seconds to guess. You were fast!"
            )
            restart_game()
            break
