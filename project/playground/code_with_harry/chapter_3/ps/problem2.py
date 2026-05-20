name = input("enter your name: ")
date = input("enter the date: ")
letter = f'''
Dear {name},
You are selected!
{date}
'''

print(letter)
letter2 = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''

print(letter2.replace("<|Name|>", "pranav").replace("<|Date|>", "12th sept 2025"))


