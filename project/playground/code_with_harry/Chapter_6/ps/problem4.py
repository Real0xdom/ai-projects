# Write a program to find whether a given username contains less than 10 characters or not.

username = input("please enter your username: ")

if len(username) <= 10 :
    print("this username is valid")
else:
    print("this username is not valid")