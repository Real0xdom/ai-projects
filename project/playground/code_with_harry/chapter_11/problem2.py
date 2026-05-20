# . Create a class ‘Petsʼ from a class ‘Animalsʼ and further create a class ‘Dogʼ from ‘Petsʼ.
# Add a method ‘barkʼ to class ‘Dogʼ.

class animals:
    animal = "dog"
class pets(animals):
    dog = "ronny"
class dog(pets):
    @classmethod
    def bark(self):
        print(f"{pets.dog} breed is barking bow bow")
a = pets()
b = dog()
b.bark()