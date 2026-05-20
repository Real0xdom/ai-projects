# Write a program to input eight numbers from the user and display all the unique numbers
# (once).

unique_num = set()
while True:
    num = int(input("please enter any number: "))
    unique_num.add(num)
    if len(unique_num) == 8: 
        print(f"the unique numbers from your given numbers are {unique_num}")
        break