# Write a python function to print first n lines of the following pattern.
# ***
# **
# *

#  for n = 3

def star_printer(n):
    for i in range(n):
        print(" " * i + "*" * (n-i))
        

star_printer(3)


