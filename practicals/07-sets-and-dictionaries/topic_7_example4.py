#!/usr/bin/env python 3

if __name__ == "__main__":
    name = input("Enter your name: ")
    name_comp = name.lower()
    #listed_names = str(input("Enter a list of your name: ")).split(", ")
    #name_split = listed_names.split()
    names = ("calum", "brandon", "james")
    #names = sorted(listed_names)
    if name_comp in names:
        print("You are listed in the set of known names")
    else:
        print("You are not listed in the set of known names")

    #print(listed_names)
    print(name)
    print(name_comp)
