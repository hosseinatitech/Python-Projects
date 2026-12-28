# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 13:41:07 2026

@author: M&N
"""

class classname():
    def __init__(self):
        #self.param1 = param1     #atteribvte
        print("obtect certaed")
    def say_hello(self):         #method
        print("hello")
        
a = classname()                 #self = a

a.say_hello()



class Book():
    def __init__(self , page, name):
        self.pages = page
        self.name = name
    def newbook(self):
        print("add new book",self.name)
mybook = Book(452, "cprogeram")
mybook.newbook()

print(mybook.pages)

print(mybook.name)






class prson():
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def moerfi(self):
        print("my name is ", self.name)
        print("i am is" , self.age , "old years")
        
person1 = prson("hossein", 28)

person2 = prson("ali", 30)

person1.moerfi()

person2.moerfi()



class Student():

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show_info(self):
        print("نام دانشجو:", self.name)
        print("نمره:", self.score)


student1 = Student("Ali", 18)

student1.show_info()




class Student():

    def __init__(self, name, score):
        self.name = name
        self.score = score

    def check_result(self):

        if self.score >= 10:
            print(self.name, "قبول شد")

        else:
            print(self.name, "مردود شد")


student1 = Student("Ali", 18)
student2 = Student("Sara", 8)

student1.check_result()
student2.check_result()


class BankAccount():

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("واریز انجام شد")

    def withdraw(self, amount):

        if amount <= self.balance:
            self.balance -= amount
            print("برداشت انجام شد")

        else:
            print("موجودی کافی نیست")

    def show_balance(self):
        print("صاحب حساب:", self.owner)
        print("موجودی:", self.balance)


account1 = BankAccount("Hossein", 1000000)

account1.deposit(500000)

account1.withdraw(200000)

account1.show_balance()







