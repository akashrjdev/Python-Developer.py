#operators

#1. Arithmetic operators
x = 10 #assigning value(10) to variable x
y = 20 #assigning value(20) to variable y

x = x + y #addition
x += y #addition assignment

x1 = 10 #assigning value(10) to variable x
y1 = 20 #assigning value(20) to variable y
x1 = x1 - y1 #subtraction  
x1 -= y1 #subtraction assignment


x2 = 10 #assigning value(10) to variable x
y2 = 20 #assigning value(20) to variable y
x2 = x2 * y2 #multiplication
x2 *= y2 #multiplication assignment

print(x)
print(x1)
print(x2)

#comparison operators
a = 10
b = 20
c = a == 10 #equality
d = a != b #inequality
e = a > b #greater than
f = a < b #less than
g = a >= 10 #greater than or equal to
h = a <= 10 #less than or equal to

print(c)
print(d)
print(e)
print(f)
print(g)
print(h)

#logical operators
a = 5
b = 10
print(a < 10 and b > 5) #and operator
print(a < 10 or b > 5) #or operator
print(not(a < 10 and b > 5)) #not operator
print(not(a < 10 or b > 5)) #not operator
print(True and False) #and operator
print(True or False) #or operator


#membership operators

list = [1, 2, 3, 4, 5]

print(1 in list) #in operator
print(6 not in list) #not in operator

s = "Akash is a good boy"
print("Akash" in s) #in operator
print("Vikas" not in s) #not in operator
print("k" in s) #in operator    
print("z" in s) #in operator
print("k" not in s) #not in operator


s1 = "Akash is a good boy"
s2 = "ak is a bad boy"
print("k" in s2 and s1) #and operator

#bitwise operators
a = 5 #101 in binary
b = 3 #011 in binary
c = a & b #bitwise AND
d = a | b #bitwise OR
e = a ^ b #bitwise XOR
f = ~a #bitwise NOT
g = a << 1 #left shift
h = a >> 1 #right shift

print(c)
print(d)
print(e)
print(f)
print(g)
print(h)