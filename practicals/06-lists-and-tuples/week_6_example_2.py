#!/usr/bin/env python 3

import random

if __name__ == "__main__":

    sides = int(input("Enter number of sides: "))
    no_of_rolls = int(input("Enter number of rolls: "))
    all_roles = []
    ratios = []

    for x in range(no_of_rolls):
        current_role = random.randint(1, sides)
        all_roles.append(current_role)


    for x in range(sides):
        ratios.append(all_roles.count(x+1))

    for x in range(sides):
        print(f"The number of {x+1}'s is {ratios[x]} and the percentage is {ratios[x]*100/no_of_rolls}")

