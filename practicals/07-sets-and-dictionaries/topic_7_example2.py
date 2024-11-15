#!/usr/bin/env python 3

if __name__ == "__main__":
    stock = {"apple": 10, "orange": 15, "pear": 11, "banana": 13}
    for item,price in stock.items():
        print(item, "has a price of ", price)