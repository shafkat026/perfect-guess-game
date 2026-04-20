# PROJECT – THE PERFECT GUESS 

# We are going to write a program that generates a random number and asks the user to guess it. 
# If the player’s guess is higher than the actual number, the program displays “Lower number please”. 
# Similarly, if the user’s guess is too low, the program prints “higher number please” 
# When the user guesses the correct number, the program displays the number of guesses the player 
# used to arrive at the number. 

import random

Num = random.randint(0,999)
name = input("Enter your name: ").title()

guess=0

while True:
    Player = int(input("Guess the Number: "))
    guess += 1

    if Player < Num:
        print("Higher number please")
    elif Player > Num:
        print("Lower number please")
    else:
        print(f"Guessed it! Number of guesses: {guess}")
        break




# -------- LEADERBOARD SYSTEM --------


with open("leaderboard.txt", "a") as f:
    f.write(f"{name},{guess}\n")


# Read and sort leaderboard
scores = []

with open("leaderboard.txt", "r") as f:
    for line in f:
        n, g = line.strip().split(",")
        scores.append((n, int(g)))

# Sort by guesses (lower is better)
scores.sort(key=lambda x: x[1])

print("\n🏆 Leaderboard (Top 5):")
for i, (n, g) in enumerate(scores[:5], start=1):
    print(f"{i}. {n} - {g} guesses")