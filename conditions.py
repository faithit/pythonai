#if statement
#if condition:
    #block of code to be executed if the condition is true
x=10
if x>5:
    print(x,"is greater than 5")

print("code outside the if statement")
#if ..else statement
#if condition:
    #block of code to be executed if the condition is true
#else:
    #block of code to be executed if the condition is false
age=16
if age>=18:
    print("you can drive")
else:
    print("you cannot drive")
#a Program that asks user to enter their age and
#  checks if they are eligible to vote or not.
user_age=int(input("what is your age?:"))
if user_age>=18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")