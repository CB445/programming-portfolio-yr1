#!/usr/bin/env python 3


if __name__ == "__main__":

    f = open("info.txt")
    with open("info.txt") as f:
        lines = f.readlines()
        print(lines)
