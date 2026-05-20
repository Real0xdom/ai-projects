# 1. Create a class “Programmer” for storing information of few programmers working at
# Microsoft.

class programmer():
    def __init__(self, name, launguage, salary):
        self.name = name
        self.launguage = launguage
        self.salary = salary

    def greet(self):
        print(self.name)



pranav = programmer("pranav", "python", "30 lakhs")


pranav.greet()