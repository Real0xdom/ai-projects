fruits = []

while True:
    fruit = input("please enter fruit name : ")
    fruits.append(fruit)
    print(f"you can enter {7-len(fruits)} fruits to the list")
    if len(fruits) == 7: 
        Print("Done thats how much i can hold")
        break
print(fruits)