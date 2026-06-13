import random

score = 0

while True:
    print("\n===== NUMBER GUESSING GAME =====")

    number = random.randint(1, 100)
    max_attempts = 10
    attempts = 0

    print("I have selected a number between 1 and 100.")
    print(f"You have {max_attempts} attempts to guess it.")

    while attempts < max_attempts:
        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess == number:
            print("Congratulations! You guessed the correct number.")
            round_score = max_attempts - attempts + 1
            score += round_score
            print("Score earned this round:", round_score)
            break

        elif guess < number:
            print("Too Low!")

        else:
            print("Too High!")

        print("Attempts left:", max_attempts - attempts)

    else:
        print("Sorry! You have used all attempts.")
        print("The correct number was:", number)

    print("Total Score:", score)

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        print("Final Score:", score)
        break