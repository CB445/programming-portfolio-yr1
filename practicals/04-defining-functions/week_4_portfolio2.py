#!/usr/bin/env python 3

def count_upper_lower(s):
    upper_count = 0
    lower_count = 0

    for char in s:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1

    return upper_count, lower_count


if __name__ == "__main__":

    test_string = str(input("Enter a sentence:"))

    uppercase_count, lowercase_count = count_upper_lower(test_string)

    print(f"Uppercase letters: {uppercase_count}")
    print(f"Lowercase letters: {lowercase_count}")
