# . Write a recursive function to calculate the sum of first n natural numbers.

def recursive_sum(n):
    if n == 1 or n == 0:
        return 1
    return n + recursive_sum(n -1)

value = int(input("please enter the number: "))

print(f"the sum of first n natural numbers of value {value} is {recursive_sum(value)}")