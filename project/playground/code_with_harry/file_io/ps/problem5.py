# 5. Repeat program 4 for a list of such words to be censored.
words = ["donkey", "monkey", "Donkey", "Monkey"]

with open("jokes.txt", "r") as f:
    content = f.read()
    for i in words:
        content = content.replace(i, "####")

with open("jokes.txt", "w") as f:
    f.write(content)