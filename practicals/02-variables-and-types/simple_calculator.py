#!/usr/bin/env python 3

if __name__ == "__main__":
    print("------------------")
    print("Simple calculator")
    print("------------------")
    print()
    print("Enter two numbers: ")
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    operator = input("please enter operator:+, -, *, / ")

    if operator == "+":
        print(number1 + number2)
    elif operator == "-":
        print(number1 - number2)
    elif operator == "*":
        print(number1 * number2)
    elif operator == "/":
        print(number1 / number2)


