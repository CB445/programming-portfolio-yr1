#!/usr/bin/env python 3
import string


def hello_world(name):

    print(f"Hello {name}")
    print("this is my password checker")
    print("please use the following rules")
    print("between 8 and 15 characters")
    print("contains at least ONE uppercase letter")
    print("contains at least ONE lowercase letter")
    print("contains at least ONE digit")
    print("contains at least ONE special character")


def is_password_correct_length(password, min =8, max =15):
    if len(password) < min:
        return False
    elif len(password) > max:
        return False
    return True

def does_password_contain_uppercase(password, number = 1):
    total = 0
    for letter in password:
       if letter.isupper():
           total += 1
    return total >= number

def does_password_contain_lowercase(password, number = 1):
    total = 0
    for letter in password:
        if letter.islower():
            total += 1
    return total >= number

def does_password_contain_digits(password,number = 1):
    total = 0
    for letter in password:
        if letter.isdigit():
            total += 1
    return total >= number

def does_password_contain_special_characers(password,number = 1):
    total = 0
    for letter in password:
        if not letter.isalnum():
            total += 1
    return total >= number



if __name__ == "__main__":


    hello_world(input("What is your name? "))
    password = input("What is your password? ")

    rules_broken = 0
    if not is_password_correct_length(password):
        print("needs to be between 8 and 15 characters")
        rules_broken += 1
    if not does_password_contain_uppercase(password):
        print("password contains uppercase ")
        rules_broken += 1
    if not does_password_contain_lowercase(password):
        print("password contains lowercase")
        rules_broken += 1
    if not does_password_contain_digits(password):
        print("password contains digits")
        rules_broken += 1
    if not does_password_contain_special_characers(password):
        print("password contains special characters")
        rules_broken += 1

if rules_broken == 0:
    print(f"Your password {password} is fine")

