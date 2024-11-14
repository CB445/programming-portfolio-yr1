#!/usr/bin/env python 3

if __name__ == "__main__":

    number = int(input("Enter value"))
    lower = 0
    upper = 100

    if lower <= number <= upper:
        print("number is good")
    else:
        print("number is bad")