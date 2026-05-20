# Attempt problem 3 using while loop.

step_number = int(input("please enter the number: "))

# for i in range(step_number, (step_number*10)+1, step_number):
#     print(i )
number_in_table = 1

while number_in_table <= 10:
    print(number_in_table * step_number)
    number_in_table +=1