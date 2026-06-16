# a = 10
# b = 0
# try:
#     print(a/b)
# except:
#     print("can not devide by 0")

# print("Hello World")







# # polymorphism TASK 1
# class Car:
#     def drive(self):
#         print("Car is Driving")

# class Bike:
#     def drive(self):
#         print("Bike is Driving")

# class Cycle:
#     def drive(self):
#         print("Cycle is Driving")

# d = Car()
# d.drive()

# d = Bike()
# d.drive()

# d = Cycle()
# d.drive()




# # Encapsulation TASK 2
# class MobilePhone:
#     __battery = 100

#     def charge(self):
#         if self.__battery <100:
#             self.__battery +=10
#             print(f"Battery chargerd ! current battery {self.__battery}")
#         else:
#             print("Not charged ")

#     def use_phone(self):
#         self.__battery -= 10
#         print(f"Use Phone ! : {self.__battery}")

#     def check_battery(self):
#         print(f"show battery : {self.__battery}")

# phone = MobilePhone()
# phone.check_battery()
# phone.use_phone()
# phone.charge()






# # Abstraction TASK 3
# from abc import ABC , abstractmethod
# class  Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass

#     @abstractmethod
#     def stop(self):
#         pass

# class car(Vehicle):
#     def start(self):
#         print(" Car Started ")

#     def stop(self):
#         print(" car stopped ")

# class  bike(Vehicle):
#     def start(self):
#         print(" bike started ")

#     def stop(self):
#         print(" bike stopped ")

# drive = car() , bike()
# drive.start()
# drive.stop()







# # Exception handling TASK 4
# a = 100
# try :
#     b = int(input("enter the number :"))
#     print(a/b)
# except ValueError:
#     print("Sirf Number enter karo ")

# except ZeroDivisionError:
#     print("zero se divide nahi kar sakte ")
    





# # TASK 5 (add name and marks of student)
# f=open("studentsdata.txt","w")
# f.write("Name\t\tMarks")
# f.close()
# print("file created!!")

# f=open("students_file.txt","a")
# f.write("\nvikas\t\t96")
# f.write("\nYash\t\t98")
# f.write("\nRavi\t\t70")
# f.write("\njohn\t\t60")
# f.write("\nsharad\t\t68")
# f.close()
# print("data added!!")







# #TASK 6 ( list )
# name = ["Rahul", "Priya", "Rohan", "Sneha", "Amit", "Pooja", "Vikas", "Neha", "Raj", "Anita" ]
# print(name[0:5])
# print(name[5:])
# print(name[::2])
# name.append("Riya")
# print(name)
# name.remove("Rahul")
# print(name)






# #TASK 6 ( list )
# fruit = ["apple", "banana", "mango", "orange", "grapes"]
# print(fruit[:3])
# fruit.append("pineapple")
# print(fruit)
# fruit.remove("banana")
# print(fruit)




# #TASK 6 ( tuple )
# tuple = ("rahul " , "20" , "pune" , "python")
# Name , age , City , Cource = tuple
# print("Name : " , Name)
# print("Age : " , age)
# print("City : " , City)
# print("Cource : " , Cource)




# # TASk 7 (SET)
# students = ["Rahul", "Priya", "Rahul", "Rohan", "Priya", "Sneha"]
# print(students)
# students.append("amit")
# print(students)
# students.remove("Rohan")
# print(students)




# #TASK 8 ( DICTIONARY )
# marks = {
#     "rahul":85,
#     "priya":90,
#     "rohan":65
# }

# for name , mark in marks.items():
#     if mark > 75:
#         print(f"{name} - pass with {marks}")
#     else:
#         print(f"{name} - failed")
