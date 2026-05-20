# 2. Write a python program using function to convert Celsius to Fahrenheit.

def cel_to_fah(celcius):
    Fahrenheit = (celcius * 9/5) + 32
    return Fahrenheit

cel = int(input("please enter celcius: "))
print(f"'{cel}' celcius is {cel_to_fah(cel)} Fahrenheit")