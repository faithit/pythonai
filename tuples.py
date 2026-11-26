#tuples-used to store multiple items in a single variable
#ordered and  caanot be changed(immutable)
hobbies=("swimming","hiking","reading","eating")
print(hobbies)
print(type(hobbies))
#accessing item using index
print(hobbies[0])
#len()
print(len(hobbies))
#loop
for hobby in hobbies:
    print(hobby)