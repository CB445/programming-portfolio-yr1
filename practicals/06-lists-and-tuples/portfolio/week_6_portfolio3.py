def is_prime(n):
    """
    Determines if n is a prime number.
    Returns True if n is prime, False otherwise.
    """
    # A prime number must be greater than 1
    if n <= 1:
        return False
    # Check divisibility from 2 up to the square root of n
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# Test the function with user input
if __name__ == "__main__":
    try:
        # Prompt the user to enter an integer
        number = int(input("Enter an integer to check if it is prime: "))

        # Check if the number is prime and display the result
        if is_prime(number):
            print(f"{number} is a prime number.")
        else:
            print(f"{number} is not a prime number.")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")