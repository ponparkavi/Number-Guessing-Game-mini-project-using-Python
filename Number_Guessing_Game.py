
# Number Guessing Game
import random

def play_game():

    n = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    print("\n===== NUMBER GUESSING GAME =====")
    print(" !! Guess a number between 1 and 100 !! ")
    print("You have 7 attempts!")
    print("Enter 0 to quit the game.\n")

    while attempts < max_attempts:

        try:
            user = int(input("Enter your guess: "))

            if user == 0:
                print("Game exited!")
                print("The correct number was:", n)
                return

            if user < 1 or user > 100:
                print("Please enter a number between 1 and 100!!")
                continue

            attempts += 1
            remaining = max_attempts - attempts

            if user == n:
                print("\n Congratulations! You guessed correctly! ")
                print("Total attempts : ", attempts)
                print("Score : ", (max_attempts - attempts + 1) * 10)
                break

            elif user > n:
                print("Too High!")

            else:
                print("Too Low!")

            difference = abs(user - n)

            if difference <= 5:
                print("Hint: Very close!")
            elif difference <= 15:
                print("Hint: You are getting closer!")

            print("Remaining attempts:", remaining)
            print("-" * 35)

        except ValueError:
            print("Invalid input! Please enter a number.")

    else:
        print("\n Game Over! You used all your attempts.")
        print(" The correct number was : ", n)


while True:
    play_game()

    choice = input("\n Do you want to play again? (yes/no): ").strip().lower()

    if choice != "yes":
        print("Thanks for playing!")
        break
