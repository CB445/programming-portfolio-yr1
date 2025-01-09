#!/usr/bin/env python 3


if __name__ == "__main__":


    f = open("mpg_data.txt")
    for line in f:

        numbers = line.split()
        print(numbers)
        # couldnt figure out how to split numbers into separate variables
        num1 = 57.4
        num2 = 62.3
        num3 = 58.9
        num4 = 48.9
        num5 = 55.00

        mean = (num1 + num2 + num3 + num4 + num5) / 5
        print(mean)
        if num1 > num2:
            num1 > num3;
        elif num2 > num3:

        if num4 > num5
            b2













    f.close()