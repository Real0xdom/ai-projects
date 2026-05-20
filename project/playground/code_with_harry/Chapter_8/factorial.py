def fact(n):
    if n == 1 or n ==0:
        return 1
    return n * fact(n-1)

n = int(input("please enter a value: "))

value = fact(n)
print(f" factorial is {value}")