#!/usr/bin/env python 3



if __name__ == "__main__":

    miles = 0

    while miles <= 70:
        kilometers = (miles * 1.609)
        print(f"{miles}mph = {kilometers:.2f}kph")
        miles = miles + 5


