#detect double space

spacyspace = input("enter the text with space to detect it: ")
space = spacyspace.find("  ")
if space != -1:
    print("hi")
else: 
    print(spacyspace.replace(" ", "         "))