#!/usr/bin/env python 3


def count_uppercase_characters(my_string):
    total = 0
    for letter in my_string:
        if letter.isupper():
            total += 1
    return total

def count_lowercase_characters(my_string):
    total = 0
    for letter in my_string:
        if letter.isupper():
            total += 1
    return total

def is_password_correct_length(password, min =8, max =15):
    if len(password) < min:
        return False
    elif len(password) > max:
        return False
    return True

if __name__ == "__main__":
    my_string = input("Enter a string: ")
    #total_uppercase_characters = count_uppercase_characters(my_string)
    #total_lowercase_characters = count_lowercase_characters(my_string)

    #print(f"Total uppercase characters: {total_uppercase_characters} "
          #f"and total lowercase characters: {total_lowercase_characters}")
    print(is_password_correct_length(my_string))