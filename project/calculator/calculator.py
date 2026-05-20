while True:
    print("Select operation.")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    choice = input("Enter choice(1/2/3/4/5): ")
    if choice in ('1', '2', '3', '4'):
        while True:            
            try:
                num1 = float(input("Enter first number: "))
                break
            except ValueError:
                print("Error: Invalid input. Please enter a number.")
        while True:
            try:
                num2 = float(input("Enter second number: "))
                break
            except ValueError:
                print("Error: Invalid input. Please enter a number.")
        if choice == '1':
            print(num1,"+",num2,"=", (num1)+(num2))
        elif choice == '2':
            print(num1,"-",num2,"=", (num1)-(num2))
    elif choice == '3':
        print(num1,"*",num2,"=", (num1)*(num2))
    elif choice == '4':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print(num1,"/",num2,"=", (num1)/(num2))
    elif choice == '5':
        print("Exiting the calculator.")
        break
    else:
        print("Invalid input")
    print("Thank you for using the calculator!")
