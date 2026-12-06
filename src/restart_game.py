import readchar


def restart_game():
    from start_game import select_difficulty, welcome_user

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
