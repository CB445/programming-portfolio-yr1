#!/usr/bin/env python 3


if __name__ == "__main__":

    f = open("info.txt")

    for line in f:
        print(line)
    f.close()

