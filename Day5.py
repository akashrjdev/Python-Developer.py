# lists in python
item1  = "Bru"
item2 = "sugar"
item3 = "milk"

print(item1,item2,item3)

# for this problem we use list

items = ["Bru","sugar","milk"] # list is order ,do not repeate same item

print(items[0])
print(items)

items = ["Bru","sugar","milk",1,True] #integer and boolean are also accepted on list
items = [[1,2,3],["Bru","sugar","milk"],True] #inside the list we can also use list
print(items)


item = ["bru","sugar","milk","plate"]
print(item[-1])
print(item)
item.pop() # removeing the last item
print(item)
item.pop(0) #removing the first index item

item.append("happy happy  milk") #adding the items  in last

print(item)

item.remove("sugar") #removing the item useing name

print(item)

item.insert(1,"spoon") #inserting the item in prefarable index
print(item)

item.clear() #clearing the all item in list
print(item)

it= ["bru","sugar","milk","plate"]
it[0] = "gold coffee"
print(it)

# slicing the list

element = ["bru","sugar","milk","plate"]

print(element)
print(element[1:4:])

print(element[0:3:])
print(element[::2]) #it work based on the [start:stop:step]

print(element[0:4:2]) #it means that takeing one element and removing one element visevarsa upto 4th index

#list function and method

#1.common function

element = ["bru","sugar","milk","plate"]

print(len(element)) #it says that how many elements are there

items = [1,7,4,9,0,5]

print(sorted(items)) #sorting the items
print(sum(items)) #adding the inside list items and addition will not work on string

#2.common method

element = ["bru","sugar","milk","plate","bru"]
print(element.count("bru")) #it says that how many times we added bru

element.reverse() #reverseing the element
print(element)

#nested list for example matrix

matrix =[[1,2],[2,4]]

print(matrix)
print(matrix[0]) # indexing
