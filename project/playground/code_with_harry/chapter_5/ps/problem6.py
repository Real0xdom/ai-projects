# Create an empty dictionary. Allow 4 friends to enter their favorite language as value and
# use key as their names. Assume that the names are unique.
fav_lang = {}

while True: 
    name = input(f"please enter your name must be unique: ")
    lang = input("Please enter your fav launguage: ")
    fav_lang.update({name : lang})
    if len(fav_lang) == 4: 
        print(f"here's the result {fav_lang}")
        break