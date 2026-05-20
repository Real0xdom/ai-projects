class vector:
    def __init__(self, l):
        self.l = l

    def __len__(self):
        print("the length is ")
        return len(self.l)

v1 = vector([1,2,3]) 
print(len(v1))

print(len("pranav"))