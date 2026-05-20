# dynamically find out input type 
import ast

user_value = input("please provide any value: ")

# create try block to actually run this type evaluationn
try: 
    actual_value = ast.literal_eval(user_value)
    print(f"The actual type of {user_value} is {type(actual_value)}")
except (ValueError, SyntaxError): #expect block to catch error and if the string is not written in "" it considers it as string
    actual_value = user_value
    print(f"The actual type of {user_value} is {type(user_value)}")
