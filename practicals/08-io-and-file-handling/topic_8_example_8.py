#!/usr/bin/env python 3


# This can contain a single character that specifies whether the file is to be opened for reading (r), writing (w),
# appending (a) or reading and writing (r+).
if __name__ == "__main__":


    count = 0

    f = open("info.txt", "a")

    f.write("this is written to file")

    f.close()
