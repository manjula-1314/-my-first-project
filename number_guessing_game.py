
import random

secret_number = random.randint(1, 20)

print("Welcome to Number Guessing Game!")

while True:
    guess = int(input("Guess a number between 1 and 20: "))

    if guess == secret_number:
        print("Congratulations! Correct Guess!")
        break

    elif guess < secret_number:
        print("Too Low! Try Again.")

    else:
        print("Too High! Try Again.")
