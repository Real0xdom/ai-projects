#  A file jokes.txt contains a word “Donkey” multiple times. You need to write a program which
# replaces this word with ##### by updating the same file.

with open("jokes.txt", "r") as f:
    content = f.read()
    new_content = content.replace("Donkey", "#####").replace("donkey", "#####") 
with open("jokes.txt", "w") as f:
    f.write(new_content)