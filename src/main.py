from start_game import select_difficulty, welcome_user

welcome_user()

choice = input("Enter your choice:").strip()
select_difficulty(choice)
