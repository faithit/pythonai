#operators are used to perform operations on 
# variables and values. 
# In Python, there are several types of operators,
#  including arithmetic, comparison, logical, assignment, and bitwise operators. 
#arithemetic operators are used to perform mathematical operations such as addition, subtraction, multiplication, and division.
#addition  +
x=30
y=69
sum=x+y
print("The sum of",x,"and",y,"is",sum)
print(f"The sum of {x} and {y} is {sum}")
#subtraction -
print(f"The difference of {x} and {y} is {x-y}")
#multiplication *
print(x*y)
#division /
print(y/x)
#modulas-returns the remainder of a division operation %
print(y%x)
#exponentiation-raises a number to a power **
print(x**2)
#comparison operators are used to compare two values and return a boolean value (True or False) based on the comparison.
#>,<,==,>=,<=,!=
#equal to ==
a=70
b=30
print(a==b)
#greater than >
print(a>b)
#less than <
print(a<b)
#greater than or equal to >=
print(f"Is {a} greater than or equal to {b}? {a>=b}")
#less than or equal to <=
print(f"Is {a} less than or equal to {b}? {a<=b}")
#not equal to !=
print(a!=b)
#assignment operators are used to assign values to variables.
#=,+=,-=,*=,/=,%=,**=,//=
z=45
print(z)
#+=
z+=3 #z=z+3
print(z)
z-=1
print(z)
#logical operators AND,OR,NOT are used to combine conditional statements.
#AND-returns True if both statements are true
c=3
print(c<5 and c>1)
print(c<5 and c>10)
#or-returns True if one of the statements is true
print(c<5 or c>10)
#not-reverses the result, returns False if the result is true
print(not(c>5))