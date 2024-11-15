#!/usr/bin/env python 3

def simple_encrypt(message):
    """
    Encrypts a message by removing spaces and reversing the resulting string.
    """
    # Remove spaces and reverse the string
    return message.replace(" ", "")[::-1]


# Test the function with user input
if __name__ == "__main__":
    # Prompt the user to enter a message
    message = input("Enter a message to encrypt: ")

    # Encrypt the message and display the result
    encrypted_message = simple_encrypt(message)
    print(f"Encrypted message: {encrypted_message}")