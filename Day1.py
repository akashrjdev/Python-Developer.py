#variables

a = 100
b = 20
c = 10

print(a)
#another method to declare variables;
 
a, b, c =  100 ,20 ,10 
print(a)

#another method to declare variables;
a=b=c=100
print(a)


#variable nameing rules

#1.variable name containe letters(a-z,A-Z),numbers(0-9) and underscore(_)
#2.variable names must start with a letter or underscore(_)
#3.variable names are case sensitive(Name and name are different variables)

Age = 10
name = "Akash"
Name = "vikas"
_john = "jk"

print(name)
print(Name)
print(Age)
print(_john)


#DATA TYPES

name = "Akash" #string
age = 10 #integer
weight = 50.5 #float
is_student = True #boolean
x = None #none type

#type will tell that what type of data is stored in the variable
print(type(name))
print(type(name))
print(type(age))
print(type(weight))
print(type(is_student))


# it can be dinamically changed to another data type
is_student = 23
print(type(is_student))

#TYPE Conversion

age_1 = float(100) #converting integer to float
print(age_1)

s = "20.2"
print(float(s)+age_1) #converting string to float and adding it to age_1


#ARITHMETIC OPERATORS


a=10
b=20

print(a+b) #addition
print(a-b) #subtraction 
print(a*b) #multiplication
print(a/b) #division
print(a%b) #modulus
print(a**b) #exponential
print(a//b) #floor division
print(a>b) #greater than
print(a<b) #less than
print(a==b) #equal to
print(a!=b) #not equal to
print(a>=b) #greater than or equal top
print(a<=b) #less than or equal to

#many operators can be used in a single line
print(a+b-a*b/a%b**b//a>b<a==b!=a>=b)