while True:
    number = int(input("please input your number to check: "))
    numdiv = number/2 
    if number % 2 == 0:
        print(f"the number '{number}' is even")
    else:
        print(f"the number '{number}' is odd")
    