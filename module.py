# a module is a python file that contains reusable code
#built-in modules math,random,os,datetime
import math
import random
import os
import datetime
print(math.sqrt(25))
print(math.ceil(4.56))
print(math.floor(4.56))
print(math.pi)
print(math.pow(2,3))
#random float btwn 0-1
print(random.random())
#random int(3,7)
print(random.randint(1,7))
#os can use the module to inreract with oerating system
#get current working directory
print(os.getcwd())
# os.mkdir("hello")
#print current date
print(datetime.date.today())
#current date and time
print(datetime.datetime.now())
