# 2. Write a class “Calculator” capable of finding square, cube and square root of a number.

class calculator():
    def __init__(self, number):
        self.number = number
        print("hello keep using our calculator")    
    def square(self):
        return self.number ** 2
    def cube(self):
        return self.number ** 3
    def sqrt(self):
        return self.number ** 0.5



calculate = calculator(5)

print(calculate.cube())
print(calculate.square())
print(calculate.sqrt())
