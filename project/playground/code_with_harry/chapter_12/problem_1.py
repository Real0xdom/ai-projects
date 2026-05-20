# Write a program to open three files 1.txt, 2.txt and 3.txt. If any of these files are not
# present, a message without exiting the program must be printed prompting the same.

try:
    with open("file1.txt", "r") as f:
        content = f.read()
        print(content)
except FileNotFoundError as e:
    print(e)
try:
    with open("file2.txt", "r") as f:
        f.read()
        content = f.read()
        print(content)
except FileNotFoundError as e:
    print(e)
try:
    with open("file3.txt", "r") as f:
        f.read()
        content = f.read()
        print(content)
except FileNotFoundError as e:
    print(e)

print("thank you!")