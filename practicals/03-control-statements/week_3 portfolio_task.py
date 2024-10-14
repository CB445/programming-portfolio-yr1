#!/usr/bin/env python 3

if __name__ == "__main__":
    # task1
    #my_name = input('Hello what is your name?')
    #if my_name == '':
        #print("Hello stranger")
    #else:
        #print("Hello", (my_name), "good to meet you")

#task2,task3,task4,task5,task6
    #INVALID_WORDS = ['password', 'letmein', 'sesame', 'hello', 'justinbieber']
    #while True:
        #password = input("Enter your password. It must be 8-12 characters long: ")
        #password2 = input("Confirm your password: ")
        # Check if password length is between 8 and 12 characters
        #if len(password) < 8 or len(password) > 12:
            #print("Error: Password must be between 8 and 12 characters long.")
            #continue  # Ask for the password again

        #if password.lower() in INVALID_WORDS:
            #print("you entered an invalid word")
            #continue

        # Check if both passwords match
        #if password == password2:
            #print("Password set")
            #break

#task6
    #for i in range(13):  # Range from 0 to 12 (inclusive)
        #result = 7 * i
        #print(f"7 x {i} = {result}")

#task7
    while True:
        table_number = int(input("Enter a number between 0 and 12 for the times table: "))
        if 0 <= table_number <= 12:
            break
        else:
            print("Error: Please enter a number between 0 and 12.")

    # Display the times table for the chosen number
    for i in range(13):  # From 0 to 12 (inclusive)
        result = table_number * i
        print(f"{table_number} x {i} = {result}")

#task8
    # Get the times table number from the user
    table_number = int(input("Enter a number between -12 and 12 for the times table: "))

    # Check if the number is negative
    if table_number < 0:
        # Print the table in reverse (12 down to 0)
        table_number = abs(table_number)  # Convert the negative number to positive
        for i in range(12, -1, -1):  # From 12 to 0
            result = table_number * i
            print(f"{table_number} x {i} = {result}")
    else:
        # Print the table in normal order (0 to 12)
        for i in range(13):  # From 0 to 12 (inclusive)
            result = table_number * i
            print(f"{table_number} x {i} = {result}")

