#!/usr/bin/env python 3

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def main():
    # Prompt the user for a temperature in Celsius with a "C" suffix
    user_input = input("Enter a temperature in Celsius (e.g., 25C): ").strip()

    # Check if the input is valid (ends with 'C' and contains a number)
    if user_input[-1].upper() == 'C' and user_input[:-1].replace('.', '', 1).isdigit():
        # Convert the part before the 'C' to a float
        celsius_temp = float(user_input[:-1])
        # Convert to Fahrenheit
        fahrenheit_temp = celsius_to_fahrenheit(celsius_temp)
        # Display the result in the required format
        print(f"{fahrenheit_temp}F")
    else:
        print("Invalid input format. Please enter a temperature followed by 'C' (e.g., 25C).")


# Run the program if executed directly
if __name__ == "__main__":
    main()