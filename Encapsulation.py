# DAY 2
# class Instragram:
#     __password = "Akshay423" 
#     __followers = 600

#     def change_password(self,old,new):
#         if old == self.__password:
#             self.__password = new
#             print("password changed sucessfully")
#         else:
#             print("Wrong password ")

#     def add_followers(self):
#         self.__followers += 1
#         print(f"new follower ! total : {self.__followers}")

#     def get_follower(self):
#         print(f"followers : {self.__followers}")

# # object

# acc = Instragram()
# acc.change_password("rahut@123","newpass2422")
# acc.add_followers()
# acc.get_follower()

# # Direct access nahi milega
# print(acc.__password) #ERROR!
# print(acc.__followers) #ERROR!





# class mobile:
#     __battery = 100

#     def check_battery(self):
#         print(self.__battery)

# m = mobile()
# m.check_battery







# ABSTRACTION
# from abc import ABC , abstractmethod

# class ATM(ABC):
    
#     @abstractmethod
#     def Withdraw(self):
#         pass


#     @abstractmethod
#     def check_balance(self):
#         pass


# class SBI(ATM):
#     def Withdraw(self):
#         server = "SBI CORE BANKING SERVER"
#         language = "JAVA 8"
#         database = "Oracle D8"
        
#         print("Cash Withdraw Sucessfully")

    
#     def check_balance(self):
#         server = "SBI CORE BANKING SERVER"
#         language = "JAVA 8"
#         database = "Oracle D8"

#         print("Balance: 100000")

# sbi = SBI()
# sbi.Withdraw()
# sbi.check_balance()






# abstraction another
# from abc import ABC , abstractmethod
# class Principle(ABC):
#     @abstractmethod
#     def wear_uniform(self):
#         pass

#     @abstractmethod
#     def do_homework(self):
#         pass

# class student(Principle):
#     def wear_uniform(self):
#         print("Uniform pahen li")

#     def do_homework(self):
#         print("Homework kar liya!")

# s = student()
# s.wear_uniform()
# s.do_homework()






# exception hamndling
# a = 10
# b = 0
# try:
#     print(a/b)
# except:
#     print("can not devide by 0")

# print("Hello World")













# DAY 3
# 1
# a = 10
# b = 0
# try:
#     print(a)
# except:
#     print("cannot devide ")
# finally:
#     print("hello ")


# 2
# try:
#     num = int(input("enter the numbers : "))
#     print(10/num)
# except ZeroDivisionError:
#     print("dont devide by zero ")
# except ValueError:
#     print("type number only ")





# 3 ( JSON )
# f = open("test.txt","w")
# f.write("Hello World ")
# f.close()
# print("file created !")


# f = open("test.txt","r")
# content = f.read()
# print(content)
# f.close()


# f = open("test.txt","a")
# f.write("\n new linw added")
# f.close()
# print("data added")








