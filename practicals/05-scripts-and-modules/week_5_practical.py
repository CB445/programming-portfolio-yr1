#!/usr/bin/env python 3

if __name__ == "__main__":
#creates number variable with input from user
    number = input("Enter a number: ")
#number variable has to be int
    number = int(number)
#prints text then variable number
    print("The numbered entered was", number)

#checks if number is can be divided by 2 with no remainder
#if true run print("The numbered entered was even")
    if(number % 2) == 0:
        print("The numbered entered was even")
#if false run print("The numbered entered was odd")
    else:
        print("The numbered entered was odd")