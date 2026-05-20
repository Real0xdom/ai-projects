# 6. Write a program to calculate the factorial of a given number using for loop.

n = int(input("please tell me the number: "))
count = 1
product = 1
for i in range(1, n+1): 
    product *= i
else:
    print(f"this is ans: {product}")