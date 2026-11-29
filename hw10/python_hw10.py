#!/usr/bin/python3

import random
random_num = random.randint(1, 100)
print("Guess the number between 1 and 100")

attempts = 5
while attempts > 0:
    print(f"You have {attempts} attempts left.")
    input_num = int(input("Enter your guess: "))
    attempts -= 1
    if input_num < random_num:
        print("Too low!")
    elif input_num > random_num:
        print("Too high!")
    else:
        print("Congratulations! You've guessed the number!")
        break
else:
    print(f"Sorry, you've run out of attempts. The number was {random_num}.")
