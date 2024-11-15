#!/usr/bin/env python 3

import math

if __name__ == "__main__":
    # create by passing a dictionary
    stock = dict({"apple": 10, "banana": 15, "orange": 11})
    # create by passing keywords (only possible if keys are strings)
    stock = dict(apple=10, banana=15, orange=11)
    # create by passing list of tuples
    stock = dict([("apple", 10), ("banana", 15), ("orange", 11)])

    roots = {n: math.sqrt(n) for n in range(1, 26)}
    print(roots)

    stock["pear"] = 50 # add new key:value pair
    stock["apple"] += 1 # increase apple stock level
    print(stock)

    #kiwis = dict({"kiwi": 10})
    #stock.update(kiwis)
    stock.update(kiwi=10)
    print(stock)
    if "apple" in stock:
        print("Apples have a stock level")

    # pop the "orange" returning its stock level
    stock.pop("orange")
    stock.pop("banana")
    # update the stock to include two new fruits
    stock.update(lemmon=15, strawberry=99)
    print(stock)

    for item, level in stock.items():
        print(item, "has a stock level of", level)

    for number, item in roots.items():
        print("The square root of ", number, "is", item)

