print("Welcome to the guessing game!")
import random

number = random.randint(1, 100)
tries = 0

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    tries += 1

    if guess < number:
        print("Higher!")
    elif guess > number:
        print("Lower!")
    else:
        print(f"You got it in {tries} tries!")
        break