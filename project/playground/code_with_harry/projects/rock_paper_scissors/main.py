import random


def r_p_s(userchoose):
    computerinput = random.choice(["rock", "paper", "scissors"])
    if computerinput == userchoose:

        print("#"*5)
        print(f"It's a draw: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)
    elif (userchoose == "rock" and computerinput == "scissors") or (userchoose == "paper" and computerinput == "rock") or (userchoose == "scissors" and computerinput == "paper"):
        print("#"*5)
        print(f"you win: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)
    else:
        print("#"*5)
        print(f"computer wins: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)


userinput = int(input("Please enter the number \n1. rock \n2. paper \n3. scissors \nYour Input: "))
game = {1: "rock", 2: "paper", 3: "scissors"}
userchoose = game[userinput]
r_p_s(userchoose)
