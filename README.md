📘 Number Guessing Game (Python)

This is a simple Python Number Guessing Game created as a beginner project.
The game picks a random number between 1 and 20, and the player keeps guessing until they get it right.

✅ How I Created This Project (Step-by-Step)
1. Created a Project Folder

Went to Desktop

Right-clicked → New Folder

Named it: project1 (or any name you like)

2. Opened the Folder in VS Code

Opened Visual Studio Code

Clicked File → Open Folder

Selected the folder project1

3. Created a Python File

Inside VS Code:

Clicked New File

Named it: guess_game.py

4. Wrote the Python Code

I added this simple game code:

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

5. Saved the File

Pressed Ctrl + S (Windows) or Cmd + S (Mac)

6. Ran the Program (Mac Terminal)

macOS uses python3 instead of python, so I ran:

python3 guess_game.py


The game started and asked me to guess a number.

▶️ How to Run the Game

Make sure you have Python installed.

Open your terminal.

Navigate to the project folder:

cd path/to/project1


Run the game:

python3 guess_game.py

🧠 What I Learned

How to create a Python file

How to use random.randint()

How to use loops and conditions

How to run a Python program from the terminal

How to push a project to GitHub

🚀 Future Improvements

Add number of attempts

Add difficulty levels

Add replay option

Add colored text




<img width="464" height="115" alt="Screenshot 2025-12-23 at 10 29 19 PM" src="https://github.com/user-attachments/assets/80863285-29c1-4c08-915a-06bf6f05a25c" />
