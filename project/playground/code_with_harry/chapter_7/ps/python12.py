# 10. Write a program to print multiplication table of n using for loops in reversed order.

n = int(input("please enter the number: "))
# following is the correct order
# for i in range(n, (n *10)+1, 2):
#     print(i)

# following is the reversed order
for i in range(10, 0, -1):
    print(i* n)

