#try..except is used for exception handling
"""
try:
     block of code that can cause an error
except:
    code that runs incase of an error
"""
try:
    num=int(input("enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("you cannot divide a number by zero")
#name error
try:
    print(x)
except NameError:
    print("The variable is not defined")
#try..except..else..finaly
#else-runs if no exception occurs
#finally-always runs exeption or not
try:
    age=int(input("enter you age: "))
except ValueError:
    print("please enter a valid number")
else:
    print("you are ",age ,"years old")
finally:
    print("This always executes")



