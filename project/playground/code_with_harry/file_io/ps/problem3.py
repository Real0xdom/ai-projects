# Write a program to generate multiplication tables from 2 to 20 and write it to the different
# files. Place these files in a folder for a 13-year-old.

def multiplication(number, file_handler):
        file_handler.write(f"{number} table starts \n")
        for i in range(1, 11):
            file_handler.write((f"{number} x {i} = {number * i} \n"))
        file_handler.write(f"{number} table ends\n")


#instead of constatly opening and closing the file we define loop in with and use f action to write to it 
with open("13-year-old\multiplication_table.txt", "w") as f:
    for no in range(1, 21):
        multiplication(no, f)
