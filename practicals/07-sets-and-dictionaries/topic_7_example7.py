#!/usr/bin/env python 3

if __name__ == "__main__":
    vowels = set({"a", "e","i"})
    print(sorted(vowels))

    vowels.update("o","u")
    print(sorted(vowels))