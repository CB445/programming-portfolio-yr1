#!/usr/bin/env python 3


def miles_kilometers():

    miles = float(input("Enter the miles: "))

    if miles <= 0:
        print("Please enter a positive number")
        return miles_kilometers()
    else:
        kilometers =(miles * 1.609)
        print(f"{miles} miles is the same as {kilometers:.2f} kilometers")



if __name__ == "__main__":
    miles_kilometers()