#!/usr/bin/env python 3
#A program to simple encrypt a word

if __name__ == "__main__":
    my_word = input("Enter a word: ")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    caesar_key = 5
    encrypted_word = ""
    #hello => mjggt
    for i in my_word:
        start_count = alphabet.find(i)
        new_letter = alphabet[(start_count+caesar_key)%26]
        encrypted_word += new_letter

    print(encrypted_word)
