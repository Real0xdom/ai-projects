# 1. Write a program to print multiplication table of a given number using for loop.

step_number = int(input("please enter the number: "))

for i in range(step_number, (step_number*10)+1, step_number):
    print(i )