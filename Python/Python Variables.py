print("Hello world!")
#this is my first intro into python leaning from W3School

#Python syntax
if 3 > 4:
 print("Four is greater")
if 5 > 2:
    print("5 is greater")

if 4 > 2:
 print("Learn Python")
 print("IndentationError: unexpected indent Understating IT")


 #python STATEMENTS

 #This are regarded as statements / Instructions 
 print("S1")
 print("S2")
 print("S3")

 #Starting with laguages like  JAVA,C# and C++ before python whis will be a callenge;
 #---> SEMICOLONS - Are Rarely USed(Or Optional);

#Using semicolons
 print("Python"); print("is") ;print("Interesting") 

 # missing the  ; between the statements cuases a "SyntaxError: invalid syntax"
 #python output is  print();


#printing without a new line + Printing numbers + Math 
print("Python ", end="")
print("Is GOOD " , 40093 - 54 * 30 + 30/30 - (4-4))
print("For coding ")

# the end="" parameter tags the next line / statement
"""
This is 
how
we 
commment on
multiple lines in PY
"""

# variables In PYthon
# No coomand for declaring a variable Just assign

x = 5
y = 10

print(x)

#variables donot need a particular type and they can change 
x = "LCM"
print(x)

#Casting
x= str(3)
y = int(45)
z= float(87987.987)
#TYpe in orther laguages is called typeof // getting what the data type is the vaiable
print(type(z))

#Variables in python are Not Ccase sensitive 
"""
if a = 4
   A = "JRF"
   A will not overide a 
"""
#Many variables in Python
j,k,l= "Orange", "Banana", "Money"
print(j)
print(k)
print(l)

#many variabels inside a array

x1 = ["Learn","Learn2","Learn3"]
y,z,x = x1
print(y)
print(z)
print(x)

#global key word for variables
x = 65

def func1():
 global x 
 x = 400

func1()
print(x )


