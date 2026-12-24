#input and output

"""
This is a simple Python program to demonstrate input and output operations.
input() function is used to take input from the user and print() function is used to display output on the screen.
input() function takes input as a string by default, so we need to convert it to the required data type using type conversion functions like int(), float(), etc.
it can be used to take input from the user and store it in a variable for further processing.
that is why we use input() function to take input from the user and store it in a variable for further processing.
"""

name = input("Enter your name: ")
print("Hello"+ name)

age = int(input("Enter the  age:"))
print("your age is", age,"\n")


#simple example

print("love story\n")
boy_name = input("Enter your name: ") 
boy_age = int(input("Enter your age: "))
girl_name = input("Enter your girlfriend name: ")
girl_age = int(input("Enter your girlfriend age: "))

#using abs() function to find the absolute value of the age difference
age_diff =abs(boy_age - girl_age)

#cancatenation of string
print(boy_name +" loves "+ girl_name + "age difference is" ,age_diff) 

#farmated string
print(f"{boy_name} loves {girl_name} Their age difference is {age_diff}.") 

# commenting in python


# This is a single-line comment
# in sigle line comment we use # symbol before the comment
# only one line can be commented in single line comment



# this is a multi-line comment
# in multi-line comment we use triple quotes before and after the comment
# we can give double or single quotes in multi-line comment
# comments are used to explain the code and make it more readable


