letter = "Dear Harry, \nthis python course is nice. \nThanks!"
print(letter)
letter2 = input("please enter the string to format: ")
formattedletter2 = letter2.replace(",", ",\n").replace(".", ".\n").replace("!", "!\n")
print(formattedletter2)