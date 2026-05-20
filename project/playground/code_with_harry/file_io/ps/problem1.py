#  Write a program to read the text from a given file ‘poems.txtʼ and find out whether it
# contains the word ‘twinkleʼ
readpoem = open("poems.txt")
checktwingkle = readpoem.readlines()
print(checktwingkle)
readpoem.close()

for i in checktwingkle:
    if ("twinkle" in i):
        print(f"this line {i} contains the word 'twinkle'")
    else:
        continue