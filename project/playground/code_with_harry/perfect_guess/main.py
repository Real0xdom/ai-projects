from random import randint
print("1. let computer choose the number \n2. Let you choose the number ")
choice = int(input("please enter the game number you want to play: "))
if choice == 1:
    n = randint(1,100)
    i = -1 
    guesses = 0
    while (i != n):
        i = int(input("Please enter your Guess: "))
        guesses += 1
        if i < n:
            print("Please select the Higher number please")
        else:
            print("Please select the Lower number please")
    print(f"You have selected the correct number {n} in the {guesses} guesses")
elif choice == 2:
    low = 0 
    high = 100
    pcguess = 0
    guesses = 0
    while True: 
        pcguess = (low + high) //2
        guesses +=1
        print(f"my guess is :  {pcguess}")
        feedback = int(input("1. Higher\n2. Lower\n3. correct\nInput: "))
        if feedback == 3:
            print(f"Hurray i have guessed the {pcguess} in {guesses} tries")
            break
        elif feedback == 1:
            low = pcguess + 1
        else:
            high = pcguess - 1
