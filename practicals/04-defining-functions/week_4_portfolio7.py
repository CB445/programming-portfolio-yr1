#!/usr/bin/env python 3

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def get_temperature():
    # Prompt the user for a temperature in Celsius with a "C" suffix
    user_input = input("Enter a temperature in Celsius (e.g., 25C): ").strip()

    # Validate that the input ends with 'C' and contains a number
    if user_input[-1].upper() == 'C' and user_input[:-1].replace('.', '', 1).isdigit():
        return float(user_input[:-1])  # Convert to a float and return
    else:
        print("Invalid input format. Please enter a temperature followed by 'C' (e.g., 25C).")
        return None


def main():
    temperatures = []

    # Collect exactly 6 valid temperatures
    while len(temperatures) < 6:
        temp = get_temperature()
        if temp is not None:
            temperatures.append(temp)

    # Convert to Fahrenheit and calculate statistics
    temperatures_fahrenheit = [celsius_to_fahrenheit(temp) for temp in temperatures]
    max_temp = max(temperatures_fahrenheit)
    min_temp = min(temperatures_fahrenheit)
    mean_temp = sum(temperatures_fahrenheit) / len(temperatures_fahrenheit)

    print(f"Maximum temperature: {max_temp}F")
    print(f"Minimum temperature: {min_temp}F")
    print(f"Mean temperature: {mean_temp}F")


# Run the program if executed directly
if __name__ == "__main__":
    main()