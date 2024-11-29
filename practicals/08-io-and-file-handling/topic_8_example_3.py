#!/usr/bin/env python 3

if __name__ == "__main__":
    # Specifies a 0 ‘fill’ character and displays as hexadecimal
    val = 255
    print(f"The decimal value {val:6d} is {val:0>8X} in hex")

    # Specifies a 0 ‘fill’ character and displays as binary
    val = 23
    print(f"The decimal value {val:3d} is {val:0>8b} in binary")

    # Shows use of centre alignment, and specifies 2 digits after decimal point
    item, cost = "bread", 12.36453
    print(f"The cost of '{item:^11}' was £{cost:8.2f}")

    # Specifies a - ‘fill’ character, centre aligned with 20 min column width
    score = 125
    print(f"high score is {score:-^20}")
