#this is my todo list app

todo_list = []

print("welcome to my to do list app")

while True:
    print("---------------------------------")
    print("please choose an option from the given menu")
    print("---------------------------------")
    print(f"please select: \n 1. add task \n 2. view tasks \n 3. remove task \n 4. exit")
    choice = int(input("please enter your choice: "))
    if choice == 1:
        task = input("please enter task to add:")
        todo_list.append(task)
        print(f"the task '{task}' has been added to the todo list")
    elif choice == 2:
        print("here's the list of the tasks")
        for index, task in enumerate(todo_list, 1):
            print(f" \n {index}. {task}")
    elif choice == 3:
        print("remove the task from the todo list")
        print("here's the list of the tasks")
        for index, task in enumerate(todo_list, 1):
            print(f" \n {index}. {task}")
        remove_choice = int(input("please input the index of task you want to remove:"))
        idx = remove_choice - 1
        removed_task = todo_list.pop(idx)
    break
print("thank you for using my todo list app")
