marks = []

while True:
    mark = int(input("please enter mark : "))
    marks.append(mark)
    print(f"you can enter {6-len(marks)} marks to the list")
    if len(marks) == 6: 
        print("Done thats how much i can hold")
        break
marks.sort()
print(marks)