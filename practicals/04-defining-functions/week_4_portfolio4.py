#!/usr/bin/env python 3


def remove_last_char(s):
    # Check if the string has more than one character
    if len(s) > 1:
        return s[:-1]  # Return the string without the last character
    return s  # Return the original string if it has one or zero characters

# Run some tests if executed directly
if __name__ == "__main__":
    print(remove_last_char("Hello!"))  # Expected output: "Hello"
    print(remove_last_char("A"))       # Expected output: "A"
    print(remove_last_char(""))        # Expected output: ""