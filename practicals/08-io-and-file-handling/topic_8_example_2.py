#!/usr/bin/env python 3

if __name__ == "__main__":

    age = float(21.223)
    name = "Calum"

    print(f"{name:15} - {age:10}")

    print(f"{name:>15} - {age:<10}")
    print(f"{name:<15} - {age:>10}")

    print(f"{name:@^15} - {age:#^10}")



    print(f"{name:$^20} - {age:$^20.2f}")