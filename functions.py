#functions are reusable  block of code
#  that  does a specific task
#def functioname():
    #body of the function
#function only runs when called
#functionname()
def hello():
    print("This is a function")
#Calling the function
hello()
hello()
def  greet():
    print("hello good morning")
#calling the function
greet()
#parameters are used to store the value
#  passed to a function 
def  greetings(name):
    print("hi",name ) 
#calling the function
greetings("kamau")
greetings("mary")
def display_details(first_name,age=16):
    print(f"my name is {first_name} and  i  am {age} years old")

#calling the function
display_details("lucy",16)
display_details("james",18)
display_details("erick")
#return keyword returns a value when you call the function
#function that adds two numbers
def addTwoNumbers(a,b):
    return a+b
#calling the function
#store the returned value in a variable
result=addTwoNumbers(20,40)
print(result)
#print the returned value
print(addTwoNumbers(70,29))
#function that calculates area of a rectangle a=l*w
def areaOfRectangle(l,w):
    print(f"The area of rectangle with length {l} and width {w} is {l*w}")

#calling the function
areaOfRectangle(4,6)
areaOfRectangle(29,17)
#function that calculates are of circle a=3.14*r*r
def area_of_circle(r):
    area=3.14*r*r
    return area
#calling the function
print(area_of_circle(7))
#create a function welcome that displays student name and course