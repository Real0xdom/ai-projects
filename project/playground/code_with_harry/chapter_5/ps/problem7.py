#  If the names of 2 friends are same; what will happen to the program in problem 6??
# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and
# use key as their names. Assume that the names are unique.
fav_lang = {}

while True: 
    name = input(f"please enter your name must be unique: ")
    lang = input("Please enter your fav launguage: ")
    fav_lang.update({name : lang})
    if len(fav_lang) == 3: 
        print(f"here's the result {fav_lang}")
        break
# same friends name same key will override by next key provided with its value
# 8. If languages of two friends are same; what will happen to the program in problem 6?
# if launguages are same it will add that friends value as usual