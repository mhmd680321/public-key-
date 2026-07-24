from datetime import date
class Student:
    def __init__(self , name, age=0,):
        self.__name = name   #insitns attrboted
        self.__age = age
        

    def describe (self):
         print(f"my name is {self.__name} and my age is {self.__age}")     


    @classmethod
    def iniFormBirthYear(cls,name,birthdYear):
      return cls(name, date.today().year -birthdYear)
    
Student_1 = Student("mohammed",24)
Student_2= Student.iniFormBirthYear("majd",2001)
Student_2.describe()
Student_1.describe()