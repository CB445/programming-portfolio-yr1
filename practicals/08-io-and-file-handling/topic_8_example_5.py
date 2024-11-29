#!/usr/bin/env python 3


if __name__ == "__main__":
    name = "Calum"
    age = 21

# % replaces format!!
    print("Name is %s, and age is %.2f" % (name, age))


# similar to % replacing format rjust or ljust replace <> ect
    print(name.rjust(15), " - ", str(age).center(10))
    print(f"{name:>15} - {age:^10}")
