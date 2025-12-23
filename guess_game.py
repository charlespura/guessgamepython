import random

print("Welcome to the Number Guessing Game!")

secret = random.randint(1, 20)

while True:
    guess = int(input("Guess a number between 1 and 20: "))

    if guess == secret:
        print("🎉 Correct! You guessed the number.")
        break
    elif guess < secret:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
print("Thanks for playing!")