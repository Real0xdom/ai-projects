import pyjokes
import random

joke = pyjokes.get_jokes()

uniquejoke = random.choice(joke)

print("printing jokes ...")
print(uniquejoke)