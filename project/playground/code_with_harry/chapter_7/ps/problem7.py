# Write a program to find the sum of first n natural numbers using while loop

n = int(input("please tell me the number: "))
count = 0
sum_num = 0

while count <= n :
    sum_num += count
    count += 1
else:   
    print(f"this is the sum of all first n natural numbers: {sum_num}")
