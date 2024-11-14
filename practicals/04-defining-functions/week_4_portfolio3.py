#!/usr/bin/env python 3


def greet_user(name):
    # Format the name so the first letter is uppercase and the rest are lowercase
    formatted_name = name.capitalize()
    print(f"Hello, {formatted_name}!")

# Run the program if executed directly
if __name__ == "__main__":
    user_name = input("Enter your name: ")
    greet_user(user_name)