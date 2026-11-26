#stores data in key:value pairs
student={
    "name":"kamau",
    "age":16,
    "course":"python"

}
print(student)
print(type(student))
#accessing values .dictionary[key]
print(student["name"])
print(student["course"])
#add key:value pair
student["city"]="nairobi"
print(student)
#change value
student["name"]="lucy"
print(student)