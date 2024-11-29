#!/usr/bin/env python 3

import math


if __name__ == "__main__":

    name = input("Enter your name: ")
    addr = input("Enter your address: ")
    print(f"Your name is {name}, and your address is {addr}")


    r = int(input("Enter a number: "))

    print(f"A circle with a radius of {r} has an area of {math.pi * r * r}")

    print(f"A circle with a radius of {r} has an area of {math.pi * r * r:.4f}")

    height = 15.654
    width = 104.32

    print(f"the area of a rectangle with a {width} and height of {height} is {width * height}")

    print(f"the area of a rectangle with a {width} and height of {height} is {width * height:.3f}")

