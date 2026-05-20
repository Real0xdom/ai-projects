# The game() function in a program lets a user play a game and returns the score as an
# integer. You need to read a file ‘Hi-score.txtʼ which is either blank or contains the previous
# Hi-score. You need to write a program to update the Hi-score whenever the game()
# function breaks the Hi-score.

import random

#get the score 
f = open("Hi-score.txt")
read_score = f.readlines()
for line in read_score:
    if ("userscore" in line):
        user_score_in_str = line
        u_score = user_score_in_str.split("=")
        u_score = u_score[1]
        u_score = u_score.strip()
        u_score = int(u_score)
    if ("highscore" in line):
        high_score_in_str = line
        h_score = high_score_in_str.split("=")
        h_score = h_score[1]
        h_score = h_score.strip()
        h_score = int(h_score)
print(f"your starting score is \n{u_score} \nand Highest score is \n{h_score}")
f.close()

# define game
def game(userchoose, u_score):
    computerinput = random.choice(["rock", "paper", "scissors"])
    if computerinput == userchoose:

        print("#"*5)
        print(f"It's a draw: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)
    elif (userchoose == "rock" and computerinput == "scissors") or (userchoose == "paper" and computerinput == "rock") or (userchoose == "scissors" and computerinput == "paper"):
        print("#"*5)
        print(f"you win: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)
        u_score += 1
    else:
        print("#"*5)
        print(f"computer wins: \nyou: {userchoose} \nComputer: {computerinput}")
        print("#"*5)
        if u_score > 0:
            u_score -= 1 
    return u_score
#loop through game so no need to rerun 
while True:
    userinput = int(input("Please enter the number \n1. rock \n2. paper \n3. scissors \n4. bye\nYour Input: "))
    gameoptions = {1: "rock", 2: "paper", 3: "scissors"}

    if userinput in [1, 2, 3]:
        userchoose = gameoptions[userinput]
        u_score = game(userchoose, u_score)
    elif userinput == 4:
        break
    else:
        print("please select the correct option")

    print(f" your final score is {u_score}")

    if (u_score > h_score):
        print(f"congratulations you broke your record of Highest score\nCurrent score: {u_score}")
        h_score = u_score #update the score

#save the score

f = open("Hi-score.txt", "w")
read_score = f.write(f"userscore = {u_score}\nhighscore = {h_score}")

f.close()