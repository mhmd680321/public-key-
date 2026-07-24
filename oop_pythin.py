class Student:
    no_of_student =0  #class attrboted
    def __init__(self , name, age=0, courses ="none"):
        self.__name = name   #insitns attrboted
        self.__age = age
        self.__courses = courses
        Student.no_of_student +=1
    def get_name(self):
        return self.__name
    def set_name(self, new_name):
        self.__name =new_name  

    def get_age(self):
        return self.__age
    def set_age(self, new_age):
        self.__age =new_age   
    

    def describe (self):
         print(f"my name is {self.__name} and my age is {self.__age}")  

    def is_old(self,num):
        if self.__age <= num:
            print("student is not old")
        else:
            print("student is old")    
            

Student_1 = Student("mohammed",24, ['OOP'])

print(Student_1.get_name())

