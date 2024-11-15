#!/usr/bin/env python 3
def find_factors(n):
    """
    Returns a list of all factors of the integer n.
    """
    factors = []
    for i in range(1, n + 1):
        if n % i == 0:
            factors.append(i)
    return factors


# Test the function with user input
if __name__ == "__main__":
    try:
        # Prompt the user to enter an integer
        number = int(input("Enter an integer to find its factors: "))

        # Find and display the factors
        factors = find_factors(number)
        print(f"Factors of {number}: {factors}")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")