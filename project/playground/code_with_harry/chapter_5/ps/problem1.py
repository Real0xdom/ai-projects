# Write a program to create a dictionary of Hindi words with values as their English
# translation. Provide user with an option to look it up

dictionary = {
    "paani" : "water",
    "khana": "food",
    "baal": "hairs",
    "muh": "mouth",
    "hath": "hands",
    "pair": "legs"
}

meaninglook = input(f"please enter the hindi word from the this list {dictionary.keys()} :  ")
meaningis = dictionary.get(meaninglook)
print(f" the translation of your word '{meaninglook}' is '{meaningis}'")