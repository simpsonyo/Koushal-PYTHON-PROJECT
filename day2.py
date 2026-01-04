
# loop
# for k in range (1,10,2):
#  print(k)

 #array
#  alist=[1,2,3,4,5]
#  for i in alist:
#   print(i)


 #while loop
# n=5
# while(n!=10):
#   print(n)
#   n=n+1
#   print(n)

#loop control break;
# for i in range(1,6):
#   if i==3:
#     break
#   print(i)

#loop control continue;
# for i in range(1,6):
#  if i==3 :
#     continue
# print(i)

#loop control pass;
# for i in range (1,6):
#  if i==3:
#     print("inside",i**2)
#     pass 
# print(i)

#task
i=1
for n in range(1,11): 
   if i==5:
      continue
   if i==8:
      break
   print(n)
 
#list
fruits=["apple","banana","mango",]
print(fruits)
print(fruits[0])
fruits[1]=["orange"]


#task

a=input("enter any number")
alist=[1,2,3,4,5]
a=int(a)
found=False
for n in alist:
    if n==a:
        found=True
        print("the inputed number is there")
        break
    else:
        pass
if(not found):
        print("not present")
        