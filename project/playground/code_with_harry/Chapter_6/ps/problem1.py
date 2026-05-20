# 1. Write a program to find ?the greatest of four numbers entered by the user.

num = []
while True:
    num.append(int(input("pleaser enter the number: ")))
    if (len(num) == 4):
        print(f"the greatest number in the list is {max(num)}")
        break