#!/usr/bin/env python 3

if __name__ == "__main__":

    age = 30 #or 21 for task 1

#Task 1
    print (age > 18) #true
    print (age > 21) #false
    print (age > 31) #false

#Task 2
    print("a"<"b") #true
    print("b"<"a") #false
    print("John"<"Terry") #true

#Task3
    print("john" < "Terry") #false
    print([1,2,3]<[1,2,3]) #false
    print([1,2,2]<[1,2,3]) #true

#Task4
    print(5<10.2) #executes even though comparison is int and float but both are still numerial values
    print(5<"Monty") #errors because one is an int and one is str
    print(5<"5")

#Task5
    print(5 == "5") #will work even though one is int and one is str however coud cause logical errors
    age = input("Enter your age: ")
    print(18 == age) #false

#Task6
    print(age >=18 and age <= 65) #true
    print(age < 18 or age > 65) #false
    print(not age > 18) #false

#Task7
    print(age >=18 and age <= 65) and (not age == 30) #true

#Task8
    print(18 < age <= 65) #true
    print(18 < age and age <= 65) #true

#Task9

    weight = 150
    height = 140

    print(100 < weight and weight < 200) #true
    print(height > 131 and height < 160) #true

#Task10
    names = ["Terry","John","Micheal","Eric","Terry","Graham"]
    print("Eric" in names) #true
    print("Mark" not in names) #true
    message = "Hello there, may name is John"
    print("name" in message) #true

