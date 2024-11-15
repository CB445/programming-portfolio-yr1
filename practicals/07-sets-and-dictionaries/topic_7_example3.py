#!/usr/bin/env python 3

if __name__ == "__main__":
    sentence = "this is a sentence containing some letters"
    unique_letters = {x for x in sentence}
    sorted_unique_letters = sorted(unique_letters)
    print(sorted_unique_letters)