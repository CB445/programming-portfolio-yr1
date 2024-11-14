#!/usr/bin/env python 3


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

# Run some tests if executed directly
if __name__ == "__main__":
    print(celsius_to_fahrenheit(0))    # Expected output: 32
    print(celsius_to_fahrenheit(100))  # Expected output: 212

    print(fahrenheit_to_celsius(32))   # Expected output: 0
    print(fahrenheit_to_celsius(212))  # Expected output: 100