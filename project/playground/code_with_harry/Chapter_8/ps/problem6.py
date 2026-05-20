# 6. Write a python function which converts inches to cms.

def inch_to_cms(inches):
    centimeter = (inches * 2.54)
    return centimeter

cms = int(input("please enter inches: "))
print(f"'{cms}' inches is {inch_to_cms(cms)} centimeter")