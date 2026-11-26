#if ..elif..else statement
#if condition1:
    #block of code to be executed if condition1 is true
#elif condition2:
    #block of code to be executed if condition2 is true
#else:
    #block of code to be executed if both conditionsare false
#a program that checks student's marks and prints their grade 
# based on the marks.
#>90=A
#>80=B
#>70=C
marks=int(input("Enter your marks:"))
if marks>=90:
    print("Your grade is A")
elif marks>=80:
    print("Your grade is B")
elif marks>=70:
    print("Your grade is C")
else:
    print("needs improvement")
#logical operators-can be used to combine conditions
#and - returns true if both conditions are true
#or - returns true if one of the conditions is true
#not-reverses the condition
age=17
has_permission=True
if age>=16 and has_permission:
    print("you can enter")
else:
    print("you cannot enter")
#another example
#or - returns true if one of the conditions is true
temperature=22
if temperature>30 or temperature<10:
    print("the weather is  very extreme")
else:
    print("The weather is normal")