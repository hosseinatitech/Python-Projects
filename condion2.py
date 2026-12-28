# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 01:14:58 2026

@author: M&N
"""

my_list = ["ali", "hossein", "ahamad", "ali", "ali", "hossein"]


count1 = 0
count2 = 0
for i in my_list:
    if i == "ali":
        count1+=1
    elif i == "hossein":
        count2+=1
    
     
        
print(count1)

print(count2)

print("------------")




perso2 = {
    "name": "Ali",
    "age": 20,
    "city": "Tehran"
}

for key, value in perso2.items():
    print(key, value)
    
    
    
print("-------------")

peole1 = {"hossein" : (28, 185),
          "ali": (30, 189),
          "sara" : (45, 175)
    
    }

for i, j in peole1.items():
    print(i,j)

print("------------")

i = 1

while i <= 10:
    print(i)
    i += 1

print("------------------")


i = 1

while i <= 20:
    if i % 2 == 0:
        print(i)

    i += 1
    
"""
students = []

name = input("Enter student name (exit to stop): ")

while name != "exit":

    students.append(name)

    name = input("Enter student name (exit to stop): ")

print("Students List:")

for student in students:
    print(student)
"""
for a in [1, 2, 3, 4, 5, 6]:
    if a == 3:
        break
    print(a)
    
print("-----------")



names = ["Ali", "Sara", "Reza", "Hossein", "Maryam"]

for name in names:

    if name == "Hossein":
        print("Hossein found")
        break
    
print("---------------")

for b in [1, 2, 3, 4, 5, 6]:
    if b == 3:
        continue
    print(b)
    
    
print("--------------")

"""
names = ["Ali", "Hossein", "Reza", "Hossein", "Maryam"]

for name in names:

    if name == "Hossein":
        print("Hossein found")
        break
    
print("---------------")

for b in [1, 3, 7, 4, 3, 6]:
    if b == 3:
        continue
    print(b)


"""











