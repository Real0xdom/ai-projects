# . Create a class with a class attribute a; create an object from it and set ‘aʼ directly using
# ‘object.a = 0ʼ. Does this change the class attribute?

class test():
    a = 5

obj = test()
# obj.a = 0
print(obj.a)