#  Write a program to find whether a given number is prime or not

number = int(input("please enter the number: "))

for i in range(2, number):
    prime_or_not = number % i
    if prime_or_not == 0:
        print(f"The {number} is not prime number")
        break
else:
    print(f"The {number} is prime number")
        
