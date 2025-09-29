import random, time


def welcome_message():
    print(
        """
                Welcome to the Number Guessing Game!
                I'm thinking of a number between 1 and 100.

                Please select the difficulty level:
                1. Easy (10 chances)
                2. Medium (5 chances)
                3. Hard (3 chances)
            """
    )


def set_difficulty():
    while True:
        difficulty = int(input("Enter your choice: "))
        if difficulty == 1:
            print("""Great! You have selected the Easy difficulty level.\nLet's start the game!""")
            attempt = 10
            return attempt
        elif difficulty == 2:
            print("""Great! You have selected the Medium difficulty level.\nLet's start the game!""")
            attempt = 5
            return attempt
        elif difficulty == 3:
            print("""Great! You have selected the Hard difficulty level.\nLet's start the game!""")
            attempt = 3
            return attempt
        else:
            print("You put a wrong input!")


def generate_random_number():
    return random.randint(1, 100)


def game(attempt, random_nb):
    total_attempt = attempt
    start_time = time.time()
    while True:
        if attempt > 0:
            while True:
                user_nb = int(input("enter your guess: "))
                if user_nb in range(1, 101):
                    break
                else:
                    print("You put a wrong input!")
            
            if user_nb < random_nb:
                print("\nC'EST PLUS!!!")
                attempt -= 1
            elif user_nb > random_nb:
                print("\nC'est moins.")
                attempt -= 1
            else:
                end_time = time.time()
                elapsed_time = end_time - start_time
                used_attempt = (total_attempt - attempt) + 1
                print(f"Congratulations! You guessed the correct number in {used_attempt} attempts.")
                print(f"Time taken: {elapsed_time:.2f} seconds.")
                break
        else:
            print(f"You lost! The number was {random_nb}!")
            break


def play_or_quit():
    while True:
        user_input = input("Do you want to keep playing or Quit the game? (P/Q)")
        if user_input == "P":
            break
        elif user_input == "Q":
            print("Thanks for playing!")
            quit()
        else:
            print("You put a wrong input!")


def main():
    while True:
        welcome_message()
        attempt = set_difficulty()
        random_nb = generate_random_number()
        game(attempt, random_nb)
        play_or_quit()


if __name__ == "__main__":
    main()
