class Instragram:
    __password = "Akshay423" 
    __followers = 600

    def change_password(self,old,new):
        if old == self.__password:
            self.__password = new
            print("password changed sucessfully")
        else:
            print("Wrong password ")
