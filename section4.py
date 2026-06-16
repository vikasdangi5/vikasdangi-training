# QUESTION 8
#  Perform the following List operations: (2 Marks)
# • Create a list of 5 student names
# • Add 2 more names using append() and insert()
# • Remove a name using remove() and delete by index using pop()
# • Sort the list alphabetically and print it in reverse order
# • Slice the list to print only the first 3 elements

name = ["Rahul", "Priya", "Rohan", "Sneha", "Amit"]
name.append("Vikas")
print(name)
name.insert(5,"Ravi")
print(name)
name.remove("Rahul")
print(name)
name.pop(4)
print(name)
name.sort()
print(name)
name.reverse()
print(name)





# QUESTION 9
#  Perform the following Set and Tuple operations: (2 Marks)
# • Create a set of 5 programming languages (include 2 duplicates) — print to show uniqueness
# • Create another set of 3 languages and perform: union, intersection, difference
# • Create a tuple of 5 city names
# • Count occurrences of a city, find its index, and check if a city exists in the tuple
# • Try to modify the tuple and handle the error with a proper message

language = { "Python", "C", "Java", "C", "Python"}
print(language)
l1 = {"Html" , "python" , "JS"}
l2 = {"Html" , "Css" , "C"}
print(l1.union(l2))
print(l1.intersection(l2))
print(l1.difference(l2))
City = ("Bhopal" , "Pune" , "Banglore" , "Delhi" , "Ahedabad")
print(City.count("Delhi"))
print(City.index("Pune"))
print("Bhopal" in City)
try:
    City[0] = "Agra"
except:
    print("Error ")





# QUESTION 10
# . Perform the following Dictionary operations: (2 Marks)
# • Create a dictionary of 3 students: {'name': ..., 'age': ..., 'marks': ...}
# • Add a new student and update marks of an existing student
# • Delete a student using del and check if a key exists using 'in'
# • Loop through the dictionary and print all keys, values, and items
# • Convert all student names to a list using dict.keys()

dictionary = { "student1": { "name": "Prince", "age": 20, "marks": 85 },
"student2": { "name": "Rudrakshi", "age": 20, "marks": 90 },
"student3": { "name": "om", "age": 19, "marks": 80 } }
dictionary["student4"] = { "name": "Vikas", "age": 20, "marks": 88 }
dictionary["student1"]["marks"] = 95
del dictionary["student2"]
print("student2" in dictionary)
for key in dictionary:
    print("Key:", key)
    print("Value:", dictionary[key])
    print("Items:", key, dictionary[key])

print(dictionary)