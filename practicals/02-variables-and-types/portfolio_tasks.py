#!/usr/bin/env python 3

if __name__ == "__main__":


#task1
  my_name = input('Hello what is your name?')
  print("Hello", (my_name), "good to meet you")

#task2
  temp = int(input('Enter a temperature in Celsius: '))
  print(temp * (9/5)+32)

#task3
  st = int(input('Enter a student total:'))
  gs = int(input('Enter a group size:'))

  groups = (st // gs)
  leftover = (st % gs)
  bonus = "students"

  if leftover == 1:
    bonus = "student"

  print(f"there are {groups} groups with {leftover} {bonus} leftover")

#task4
  sweets = int(input("Enter number of sweets: "))
  students = int(input("Enter number of students: "))

  quotient = (sweets // students)
  remainder = (sweets % students)

  print(f"The teacher can give each student {quotient} and will have {remainder} left over")

