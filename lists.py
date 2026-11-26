#data structures are used for storing data
#lists,tuples,sets and dictionary
#lists-used to store multiple items in a single variable
#lists are ordered,allow duplicates  and can be modified(mutable)
subjects=["maths","english","science","kiswahili"]
print(subjects)
print(type(subjects))
#acessing list item .use index[index]
print(subjects[0])
print(subjects[2])
#change list item
subjects[0]="geography"
print(subjects)
#list  methods.append(),insert(),remove(),sort()
#append()-adds an item to the nd of the list
subjects.append("history")
print(subjects)
#insert()-adds an item ayt specific position
subjects.insert(2,"maths")
print(subjects)
#remove()-remove an an item
subjects.remove("kiswahili")
print(subjects)
#pop()
subjects.pop()
print(subjects)
#len()-counts the items in a list
print(len(subjects))
#sort-
subjects.sort()
print(subjects)
#another list
mynums=[6,9,34,1,98]
print(mynums)
#loop through a list
for subject in subjects:
    print(subject)



