# oops--behaviours/methods

# class Car:
#      def __init__(self,cname,ccolor):
           
#         self.name=cname
#         self.color=ccolor
          
#      def start(self):
#           print("car can start")
#      def drive(self):
#           print("a car can drive")
#      def stop(self):
#           print("car can stop")
# c1=Car("porche 911","black")
# c2=Car("honda city","black")
# c3=Car("maruthi 800","red")
# c1.drive()
# c1.stop()
# c3.drive()
# c2.start()
# print(c1.name)
# print(c2.name)
# print(c3.name)
# print(c1.color)
# print(c1.name)

# create a class student
# 6 attribute

# class Student:
#     def __init__(self,name,m1,m2,m3,m4,m5):
#         self.name=name
#         self.m1=m1
#         self.m2=m2
#         self.m3=m3
#         self.m4=m4
#         self.m5=m5
#     def sum_of_marks(self):
#         return self.m1+self.m2+self.m3+self.m4+self.m5
#     def average_marks_(self):
#         return self.sum_of_marks()/5
#     def display(self):
#         print(f"student {self.name} got marks of {self.m1} , {self.m2} , {self.m3} , {self.m4} , {self.m5} and has total marks of  {self.sum_of_marks()}\n and an average of {self.average_marks_()} ")     
  
# s1=Student("mohan",45,40,55,50,48)
# s2=Student("preethi",46,50,48,55,60)
# s1.display()
# s2.display()


   

# class person1:
#     def __init__(self):
#         pass
#     def read(self):
#         print("person can read")
         


# oops concept #

# class Car:
#    def __init__(self,cname,ccolor):
#     self.name=cname
#     self.color=ccolor

#     def start(self):
#         print("a car can start")
#     def drive(self):
#         print("can drive a car")
#     def stop(self):
#         print("a car can stop")

# c1=Car("porsche 911","black")
# c2=Car("honda nline","red")
# c3=Car("wolkswagon gt","red")
# print(c1.name)
# print(c2.name)
# print(c3.name)
# print(c1.color)
# print(c2.color)
# print(c3.color)

class Student:
    def __init__(self,name,m1,m2,m3,m4,m5,m6):
        self.name=name# PUBLIC ACESS MODIFIER ##
        self._m1=m1# PROTECTED ACESS MODIFIER ##
        self.__m2=m2# PRIVATE ACESS MODIFIER ##
        self.m3=m3
        self.m4=m4
        self.m5=m5
        self.m6=m6

    def sum_of_marks(self):
        return self.m1+self.m2+self.m3+self.m4+self.m5+self.m6
    def average_of_marks(self):
        average=self.sum_of_marks()/6
        return average 
    def display(self):
        print(f"Student {self.name} marks of student :{self.m1},{self.m2},{self.m3},{self.m4},{self.m5},{self.m6}\n sum of marks is : {self.sum_of_marks()} \n   average of marks {self.average_of_marks()}")
        

n1=Student("mohan",50,45,48,60,39,55)
n2=Student("anjali",60,70,35,45,50,30)
print(n1.name)
print(n1.m1)
print(n1.m2,)
n1.display()
n2.display()


        

