from array import *

a1 = array('i', [23,56,56])
# type(a1)
print(a1)
a1.append(35)
# For loop
print("For loop : ")
for i in a1:
    print(i)
    
# While loop
print("While loop : ")
i=0
while(i<len(a1)):
    print(a1[i])
    i+=1
    
li = ['rag', 'ral', 45]
dic = {2:'jan', 34:'jsn'}
tup = (34, 'joh', 'man')
print(type(li))
print(type(a1))
print(type(dic))
print(type(tup))


# a = input("Enter first digit : ")
# b = int(input("Enter second digit : "))
# c = int(a) + b
new = {'Rahul':45, 'Rohit':44}
print(new)
print(type(new))