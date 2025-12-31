import random

random_num = random.randint(1, 100)

while True:

    guess = int(input("Please enter your guess (1 - 100): "))

    if guess == random_num:
        print("Correct!")
        break

    elif guess > random_num:
        print("Too high")

    elif guess < random_num:
        print("Too low")