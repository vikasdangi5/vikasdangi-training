# # 1

# import requests
# url = "https://jsonplaceholder.typicode.com/users"
# responce = requests.get(url)
# data =responce.json()

# # print(f"Name : {data['name']}")
# # print(f"Email : {data['email']}")
# # print(f"City : {data['address']['city']}")
# # print(data)

# for user in data:
#     print(f"Name : {user['name']} - Email: {user['email']}")



# # 2

# import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# responce = requests.get(url)
# data =responce.json()

# for post in data[:10]:
#     print(f"Post Id : {post['id']} - title: {post['title']}")





# # 3  ( list )

# fruits = ["apple","banana","mango"]

# fruits.append("orrange") #add at the end
# print(fruits)

# fruits.insert(1,"grapes") #add at the position
# print(fruits)

# fruits.remove("mango")  #remove by value
# print(fruits)

# fruits.pop()   #remove lsit
# print(fruits)

# print(len(fruits))  #length
# print(fruits.sort())  #Sort




# # 4

# numbers = [1,2,3,4,5,6,7,8,9,10] ##slice
# print(numbers[0:5])
# print(numbers[5:])
# print(numbers[:5])
# print(numbers[::2])




# # 5

# number = []
# for i in range(1,6):
#     number.append(i)
# print(number)

# #comparision one way line 
# number = [i for i in range(1,6)]
# print(number)

# #even number
# evens = [i for i in range(1,11) if i%2 == 0]
# print(evens)

# #square
# squares = [i*i for i in range(1,6)]
# print(squares)

# #odd
# odds = [i for i in range(0,10) if i%2 ==0]
# print(odds)






# # 6 (list )

# name = ["Rahul", "Priya", "Rohan", "Sneha", "Amit", "Pooja", "Vikas", "Neha", "Raj", "Anita" ]
# print(name[0:5])
# print(name[5:])
# print(name[::2])
# name.append("Riya")
# print(name)
# name.remove("Rahul")
# print(name)






#DAY 4 (set)

# #1
# number = {1,2,3,4,5,6,6,7,8,8,9,9,1,10,10}
# print(number)




# #2
# student = {
#     "name" : "rahul",
#     "age":20,
#     "city":"pune"
# }

# print(student)
# print(student["name"])
# print(student["age"])

# student["location"] = "bhopal"
# print(student)
# del student ["age"]
# print(student)




# #3
#student marks system
# marks = {
#     "rahul":58,
#     "priya":55,
#     "ravi":88
# }

# for name , mark in marks.items():
#     if mark > 80:
#         print(f"{name} - pass with {marks}")
#     else:
#         print(f"{name} - failed")





# list1 = [1,2,3] #list
# list1[0] = 100
# print(list)

# tuple = (1,2,3)  #tuple
# tuple[0] = 100
# print(tuple)







# #DAY 5( NUMPY ) 
