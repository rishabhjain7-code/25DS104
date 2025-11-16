#include <stdio.h>
int main(){
    printf("Hello World");
}
#2nd Task(Grading System)
#write a code on grading system 
# where if the grade is 
mark = int(input("Enter your mark : "))

if (mark>=35 and mark<65):
    print("C")
elif(mark>=65 and mark<80):
    print("B")
elif(mark>=80 and mark<95):
    print("A")
elif(mark>=95):
    print("A++")
else:
    print("Fail")
#List: are used to store the multiple values in the single variable

a=["Rachit","Vaishnavi","Shalini",12]
print(type(a))

#Tuples: are used to store the multiple values in the single variable but tuples are immutable

a=(1,"Rachit","abc","qwe")
print(a[:3])

#Sets: are used to store the multiple values in the single variable but sets are unordered and unindexed

# a={1,2,2,2,"Rachit","Vaishnavi"}
# print(a)

#Dictionary: are used to store the multiple values in the single variable in key:value pair
a={"Name":"Rachit","Age":21,"College":"ABC"}
print(a["Name"])

#Loops:
#While Loop:

i=7
while i < 8:
    i+=1
    print(i)

count=[5]

while count >0:
    if count %2 == 0:
        print(f"{count} is even")
    else:
        print(f"{count} is odd")
    count-=


while True :
    print("Ruhan")

#For Loop :

num5=[1,2,3,4,5,6,7,8,9]

for num in nums:
    if num %2 == 0:
        print(f"{num} is even")
    else :
        print(f"{num} is odd")

for i in range(1,11,3):
    print(i)

#a = 62,75,83,23,45,55,35,88,92,100
students_marks = {"Rachit": 62, "Vaishnavi": 75, "Shalini": 83, "Amit":23, "Neha": 45, "Rahul": 55, "Priya": 35,
for student, marks in student_marks.iteam():
    if marks >= 90:
        grade = 'A+'
    elif marks >= 80:
        grade = 'A'
    elif marks >= 70:
        grade = 'B+'
    elif marks >= 60:
        grade ='B'
    elif marks >= 50:
        grade = 'C+'
    elif marks >= 40:
        grade = 'D'
    print()}
def abc(name):
    print(f"My name is {name}")

abc("Rachit")

#def Square(num)
#    return num*num

#result = Square(5)
#print("Square is ", result)


#Task
#Write a python code on book system
#make function and store the data in dictionary atleast five books
#user call the number of the book and that book need to be display
#hint :
#Use if number(Number of book) in books(dictionary)
        # print(books[number])
        
def book_system():
    books = {
        1: "To Kill a Mockingbrid by Harper Lee",
        2: "1984 by George Orwell",
        3: "The Great Gatsby by F. Scott Fitzgerald",
        4: "Pride and Prejudice' by Jane Austen",
        5: "The catcher in the Rye' by J.D. Salinger",
}

# Ask user for the book number 
number = int(input("Enter the number of the book you want to display (1-5): "))

# Check if  the number exists in the dictionary
if number in books:
    print(books[number])
else:
    print("Sorry, that number is not available.") 
    A function in Python is a defined section of code that takes an input, performs a specific task and provides an output
    In Python, operators are special symbols or keywords that perform operations on one or more values or variables, known as operands.
    They are fundamental building blocks for manipulating data, making comparisons, and controlling program flow.
    
#import person

#print(person.great("Rahit"))

from configparser import ExtendedInterpolation
from inspect import AGEN_CLOSED
from os import name
from re import X
import person  

print("Random number between 1-10:", random.randint(1,10))
colors = ["Rad", "Blue", "Green"]
print("Random color", random.choice(color))

#import datetime

# today = datetime.date.today()
# print("Today's date:", today)

# now = datetime.datetime.now()
# print("Current time:", now)

#import sys


#print("Python version:", sys.version)
#print("Platform:", sys.platform)

import math

print("Power of 2'3",pow(2,3))
print("Square root of 25:", math.sqr(25))
print("Value of pi:", math.pi)
print("Ceil of 4.3:", math.ceil(4.3))
print("Floor of 4.8:", math.floor(4.8))

#Task
# Create a function take random value using random module
# check of the value is positive or negative and print it

Windsurf: Refactor|ExtendedInterpolation
class Calculator:
    Windsurf:Refactor|Explain|Generate Docstring|X
    def add(self,a,b):
        return a+b
calc=Calculator()
print(calc.add(5,3))

Windsurf: Refactor|ExtendedInterpolation
class abc:
 Windsurf:Refactor|Explain|Generate Docstring|X
def__init__(self, name, age):
    self.name = name
    self.age = age
    
p1 = abc("Rachit", 23)
print(p1.name,p1.age)
#print(p1.age)

# class person
#     x=5
# a = person()
# print(a.x)

Windsurf:Refactor|ExtendedInterpolation
class Person:
    Windsurf:Refactor|Explain|Generate Docstring|X
    def__init__(self, name, age):
        self.name = name
        self.age = age
        
    Windsurf:Refactor|Explain|Generate Docstring|X
    def greet(self):
        print(f"My name is {self.name} and  I am {self.age} years old.")
result=Person("Rachit", 23)
result.greet()




#create class named as Rectangle
#there is attributes in it length and width
#there is method named as area which return area of rectangle
# Get input from user for a and b 
#hint:

# area  = length * width
# return = area

#l=float(input("Enter length:"))
#w=float(input("Enter width:"))

#area = Rectangle(l,w)