# this is the basic info bot which takes your informatin and stores it and saves it 
name = input("what is your Name: ")
age = int(input("what is your age: "))
city = input("which city do you live in: ")

while True:

    print("use the following menu to access this info:")
    print("1. name\n 2. city\n 3. age\n 4. Exit")
    choice = int(input("please enter your choice: "))
    if choice == 1:
        print(name)
    elif choice == 2:
        print(city)
    elif choice == 3:
        print(age)
    elif choice == 4:
        Print("thank you for using the info_bot")

        break
