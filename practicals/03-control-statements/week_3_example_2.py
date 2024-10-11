#!/usr/bin/env python 3
#A program looking at String type

if __name__ == "__main__":
    INVALID_WORDS = ["hello","world","python","monty","arthur","stranger"]
while True:
    my_word = input("Please enter a word (4-10 characters): ")

    if my_word.lower() in INVALID_WORDS:
        print("you entered an invalid word")

    if len(my_word) < 4 or len(my_word) > 10:
        print("your word needs to be between 4 and 10")
    else:
        break