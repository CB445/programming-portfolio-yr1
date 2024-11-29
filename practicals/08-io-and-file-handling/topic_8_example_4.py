#!/usr/bin/env python 3

import math

if __name__ == "__main__":

    name = "Calum"
    age = 21
    addr = "Leeds"
    r = 5

    print("Your name is {}, and your address is {}".format(name, addr))
    #Rather than just rely on the position of each replacement field, it is possible to provide a
    #positional value
    print("Your name is {1}, and your address is {0}".format(addr, name))

    #Postion defined by keyword
    print("Your name is {id}, and address is {0}".format(addr, id = name))

    print("a circle with a radius of{0} has an area of {1}".format(r, math.pi * r * r))


    print("{:@^15} - {:#^10}".format(name, age))


