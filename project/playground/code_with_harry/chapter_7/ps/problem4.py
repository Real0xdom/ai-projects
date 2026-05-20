#  Write a program to greet all the person names stored in a list ‘lʼ and which starts with S.
l = ["Harry", "Soham", "Sachin", "Rahul"]

for name in l: 
    if ("s" in name.lower()):
        print(f"Hey {name}, Your're choosen one")
    