#Class
from configparser import ExtendedInterpolation
from re import X


class Car:
    def __init__(self,brand,color):
        self.brand=brand # Attribute
        self.color=color #Attribute
        
    def drive(self): #Method
        print(f"{self.color}{self.brand} is driving 🚗")
        
# Object
car1=Car("BMW","Black")
car2=Car("Tesla","White")

car1.drive()
car2.drive()

# account = BankAccount(1000)
# account.deposite(500)
# print(account.get_balance())  #
# 1500


#Hint : it is private : self.__age=age

class Animal:
    def speak(self):
        print("Animal speaks")
        
class Dog(Animal): #Dog inherits Animal
    def speak(self):
        print("Dog barks🐶")
        
dog=Dog()
dog.speak()

# import pandas as pd

# data = {
#       'Name':['Ritik', 'Aman', 'Priya', 'Neha'],
#       'Age':[21,23,20,22],
#       'Marks': [85,90,78,88]
# }

# df = pd.DataFrame(data)
# print(df)
# print(pd.__version__)

python -m pip install pandas
import pandas as pd

data=[10,20,30,40]
s=pd.Series(data)

print(s)


#series

#import pandas as pd

# a=[1,7,2]
# myvar = pd.Series(a)
# myvar = pd.Series(a, index=['x', 'y', 'z'])
# print(myvar["y"])

# print(myvar)

# import pandas as pd

# calories = {"day1": 420, "day2":380, "day3": 390}

# myvar = pd.Series(calories)

# print(myvar)

-- create
CREATE TABLE EMPLOYEE (
  empId INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  dept TEXT NOT NULL
);

-- insert
INSERT INTO EMPLOYEE VALUES (0001, 'Clark', 'Sales');
INSERT INTO EMPLOYEE VALUES (0002, 'Dave', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0003, 'Ava', 'Sales');

-- fetch 
SELECT * FROM EMPLOYEE;

desc EMPLOYEE;

SELECT name FROM EMPLOYEE;





-- create
CREATE TABLE EMPLOYEE (
  empId INTEGER PRIMARY KEY,
  Selector TEXT NOT NULL,
  dept TEXT NOT NULL
);

-- insert
INSERT INTO EMPLOYEE VALUES (0001, 'Kartik', 'Sales');
INSERT INTO EMPLOYEE VALUES (0002, 'Ayush', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0003, 'Anas', 'Sales');
INSERT INTO EMPLOYEE VALUES (0004, 'Naman', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0005, 'Arpit', 'HeadManager');

-- fetch 
SELECT * FROM EMPLOYEE;

-- desc EMPLOYEE;

SELECT Selector FROM EMPLOYEE where empid = 0002;
SELECT Selector FROM EMPLOYEE where empid > 0001;
SELECT Selector FROM EMPLOYEE where empid < 0002;
SELECT Selector FROM EMPLOYEE where empid & 0005;



-- create
CREATE TABLE EMPLOYEE (
  empId INTEGER PRIMARY KEY,
  Selector TEXT NOT NULL,
  dept TEXT NOT NULL
);

-- insert
INSERT INTO EMPLOYEE VALUES (0001, 'Kartik', 'Sales');
INSERT INTO EMPLOYEE VALUES (0002, 'Ayush', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0003, 'Anas', 'Sales');
INSERT INTO EMPLOYEE VALUES (0004, 'Naman', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0005, 'Arpit', 'HeadManager');

-- fetch 
SELECT * FROM EMPLOYEE;

-- desc EMPLOYEE;

SELECT Selector FROM EMPLOYEE where empid = 0002;
SELECT Selector FROM EMPLOYEE where empid > 0001;
SELECT Selector FROM EMPLOYEE where empid < 0002;
SELECT Selector FROM EMPLOYEE where empid & 0005;
Update EMPLOYEE set name='Aman' where empid = 2;
SELECT * FROM EMPLOYEE;



-- create
CREATE TABLE EMPLOYEE (
  empId INTEGER PRIMARY KEY,
  Selector TEXT NOT NULL,
  dept TEXT NOT NULL
);

-- insert
INSERT INTO EMPLOYEE VALUES (0001, 'Kartik', 'Sales');
INSERT INTO EMPLOYEE VALUES (0002, 'Ayush', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0003, 'Anas', 'Sales');
INSERT INTO EMPLOYEE VALUES (0004, 'Naman', 'Accounting');
INSERT INTO EMPLOYEE VALUES (0005, 'Arpit', 'HeadManager');

-- fetch

-- delete from EMPLOYEE where empid = 2;
-- SELECT * FROM EMPLOYEE;

-- SELECT * from EMPLOYEE where empID >=0002 and empID <= 0005;
-- SELECT * from EMPLOYEE where empID >0001 and empID < 0005;

SELECT * from EMPLOYEE where NOT dept = 'Teacher';