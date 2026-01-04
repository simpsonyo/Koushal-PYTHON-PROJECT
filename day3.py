# alist=[2,3,5,6,10]
# for i in alist:
#         j=i+1     #wrong
#         for j in alist:
#          if alist[i]>alist[j]
#         alist[i]==alist[j]
#         j=j+1


# tuple
# ordered collection
# immutable(cannot be changed)
coordinates=(10,20)
print(coordinates[0])

# example
coor=(10,10)
print(type(coor))
for i in range(len(coor)):
 print(coor[i])
alist=[1,2,3,4]
print(len(alist))

# set
# unordered collection
# no duplication
# mutable
  
#   set example

# numbers={1,2,3,4,4,5}
# print(numbers)
# print(3 in numbers)
# print (4 in numbers)#check whether it is present ikn the given set or not
#     ;

#   dictionary

#   key value pairs
#   mutable
#   used for:
#   fast lookups
#   mapping relations

# adict={
#  "name":"pujan",
#  "course":"python"
# }
# for key,value in adict.items():
#     print(key,":",value) 



# indexing & slicing

# indexing
# .access single element
# slicing
# .access a range of elements
# works with
# lists,tuples,strings

# text="python"
# nums=[1,2,3,4,5,6]
# print(text[:3])
# print(text[0:2])
# print(nums[:3])
# print(nums[1:3])

# alist=["apple","banana","orange"]
# tupple=("black","white","gray")
# numbers={1,2,3,4,5}
# alist.append("orange")
# print(alist)

# numbers.add("6")
# print(numbers)


# built in fucntions
# len()-count items 
# range()-check data type

# sorted()-sort data
# example
# bubblesort
# alist=[1,2,7,8,4,3,2,3,4,5]
# for i in range (len(alist)):
#     for j in range(len(alist)):
#         if alist[i]>alist[j]:
#             temp=alist[i]
#             alist[i]=alist[j]
#             alist[j]=temp
# print(alist)           

# alpha=["a","b","c"]
# for index,value in enumerate(alpha):
#     print(index,value)
# alist=[40,55,70,85]
# print (sum(alist))
# print(max(alist))
# print(min(alist))
# alist.sort()
# print(alist)   

# functionZ&&clean code
# def greet():
#     print("hwllo nigga")
#     greet()

# def add(a,b):#here a and b are arguments
#     return a+b
# result=add(4,6)
# print(result)
# def sum(a,b):
#     return a,b,a+b
# a,b,result=sum(1,2)
# print(a,"+",b,"=",result)

# default arguments
# def greet(name="user"):
#     print("hello", name) 
# greet()
# greet("pujan")

# keyword arguments

# example
def user_info(name,age):
    print("name",name,"age",age)
user_info(age=20,name="Koushal")
    
# args(variable arguments)
# -used to pass multiple postional arguments
def total (*args):
    print(type(args))
    return sum (args)
print(total(1,2,3,4))

# kwargs(keyword arguments)
# -used to pass multiple keyword arguements
def profile(**kwargs):
    print(type(kwargs))
    for key,value in kwargs.items():
     print(key,value)
profile(name="Koushal",role="student")

def total (*args):
    return sum (args),len(args),max(args)
print(total(5,10,3,25,7))
