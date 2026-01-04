#operator overloading:example

class number:
    def __init__(self,value):
        self.value= value
    def __add__(self,other):
        return number(self.value+other.value)
    def __str__(self):
        return str(self.value)
n1 = number(10)
n2 = number(20)
print(n1+n2)    

#create a distance class:
class distance:
    def __init__(self,ft,inch):
        self.ft=ft
        self.inch=inch
    def __add__(self,other):
        total_inches = self.inch + other.inch
        extra_feet = total_inches // 12
        remaining_inches = total_inches % 12
        total_feet = self.ft + other.ft + extra_feet
        return distance(total_feet, remaining_inches)
    def __str__(self):
        return f"{self.ft}ft {self.inch}inch"

d1=distance(5,8)
d2=distance(3,9)
print(d1+d2)

#files,errors&standard library

#file handaling_basics
with open("data.txt","r") as f:
    content=f.read()
    print(content)

#file handling _basics
#write in json files
import json
data={
    "name":"pujan",
    "role":"cybersecurity"
}
with open ("user.json","w") as f:
    json.dump(data,f,indent=4)

#exception handaling-basics
try:
    x = int(input("enter a number:"))
    print(10/x)
except ValueError:
    print("invalid input")
except ZeroDivisionError:
    print("cannot divide by zero")

#file not found exception
try:
    f=open("cow.txt")
except FileNotFoundError:
    print("file not found")
else:
    print(f.read())
finally:
    print("execution finished")

#read json
import json

with open("user.json","r") as f:
    data=json.load(f)
    print(data["name"])
    print(data["role"])

#write json
import json
data={
    "name":"Hero",
    "level":3,
    "score":1500
}
with open("user.json","w") as f:
    json.dump(data,f,indent=4)

#write to text file
with open("./test.txt","a") as f:
    f.write("hello,python! \n")

#read from text file
with open("./test.txt","r") as f:
    content=f.read()
    print(content)