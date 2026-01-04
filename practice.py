# class student:
#     def __init__(self,name,age,grade):
#         self.name=name
#         self.age=age
#         self.grade=grade
#     def get_grade(self):
#         return self.grade
# class course:
#     def __init__(self,name,max_students):
#         self.name=name
#         self.max_students=max_students
#         self.students=[]
#     def add_students(self, student):
#         if len(self.students)<self.max_students:
#             self.students.append(student)
#             return True
#         return False
#     def get_average_grade(self):
#         value=0
#         for student in self.students:
#             value += student.get_grade()
#         return value / len(self.students)
# s1=student("tim",19,95)
# s2=student("bill",19,75)    
# s3=student("jill",19,65)

# Course = course("science",2)
# Course.add_students(s1)
# Course.add_students(s2)
# print(Course.get_average_grade())

#inheritance example
# class cat:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def speak(self):
#         print("meow")
# class dog:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def speak(self):
#         print("bark")

#inheritance reference and example
class pet:
    def __init__(self,name,age,group):
        self.name=name
        self.age=age
        self.group=group
    def show(self):
        print(f"i am {self.name} , i am {self.age } and i belong to the group {self.group}")
class dog(pet):
    def speak(self):
        print("bark")
class cat(pet):
    def speak(self):
        print("meow")        

c=cat("chat",56,"animalia")
c.show()
c.speak()


    
