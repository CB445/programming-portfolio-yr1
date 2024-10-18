#!/usr/bin/env python 3
import string


def hello_world(name):

    print(f"Hello {name}")


def is_password_correct_length(password, min =8, max =15):
    if len(password) < min:
        return False
    elif len(password) > max:
        return False
    print(f"Password is good")
    return True

def does_password_contain_uppercase(password):
    if password.upper() in string.ascii_uppercase:
        print("upper good")
        return True
    else:
        return False

def does_password_contain_lowercase(password):
    if password.lower() in string.ascii_lowercase:
        return True
    else:
        return False

def does_password_contain_digits(password):
    if password.isdigit():
        return True
    else:
        return False




if __name__ == "__main__":
    hello_world(input("What is your name? "))
    password = input("What is your password? ")

    is_password_correct_length(password)
    does_password_contain_uppercase(password)



