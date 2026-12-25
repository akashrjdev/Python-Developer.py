#String cancatination

first_name = "Akash"
last_name = "R J"
full_name = first_name + " " +last_name  

print(full_name)



#repetition

message = "warning! "

print(message*5)


#string method

ak = "chiTj "

print(ak.upper()) #upper
print(ak.lower()) #lower

print(ak.strip()*5) #strip method


jk="this is done"

print(jk.replace("done","john")) #replace method

name = 'Akash is "sports" person mainly "kabbadi".'
print(name)

print(len(name)) #finding the lenght (space also included)

# Accessing String character

jk = "punith D"

print(jk[3]) #in the 3rd index i will be the character
print(jk[-1])
print(jk[-2]) #in last second character will be space
print(jk[3:6:])
print(jk[3:6:2]) #line number 44 and 45 will be same giveing zero  or with out zero
print(jk[1:7:2]) 
print(jk[::2])


#escape sequences

s = "Akash \nis \ngood \nboy and \tsame time bad" #\n will be the next line and \t will be the tab space
print(s)