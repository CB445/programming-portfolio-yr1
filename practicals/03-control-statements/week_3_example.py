#!/usr/bin/env python 3
#A python program for a simple number guessing game

import random

if __name__ == "__main__":
    level = int(input("Enter a level: "))
    print(f"Please guess a number between 0 and {level}")
    cpu_guess = random .randint(0,level)
    player_turns = 0
while True:
    player_guess = int(input("Enter your guess:"))
    player_turns += 1

    if player_guess == cpu_guess:
        print(f"Congratulations! You guessed the correct answer in {player_turns} turns")
        break
    elif player_guess > cpu_guess:
        print("Your guess is too high!")
    else:
        print("Your guess is too low!")

