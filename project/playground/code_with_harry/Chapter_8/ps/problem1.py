# 1. Write a program using functions to find greatest of three numbers.

def greatofthree(num1, num2, num3):
    numbers = [num1, num2, num3]
    return max(numbers)

num1 = int(input("please define number: "))
num2 = int(input("please define number: "))
num3 = int(input("please define number: "))

great = greatofthree(num1, num2, num3)
print(f"greatest of provided numbers is {great}")