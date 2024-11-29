#!/usr/bin/env python 3


if __name__ == "__main__":
    f = open("info.txt")

    file_contents = f.read()

    print(file_contents)

    f.close()
