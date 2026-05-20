#  Write a program which finds out whether a given name is present in a list or not

familylist = ["pranav", "piyu", "guddi", "aai", "pappa"]
name = input("please enter your name: ")

if name in familylist:
    print("you're member of this family")
else:
    print("you're not member of this family")