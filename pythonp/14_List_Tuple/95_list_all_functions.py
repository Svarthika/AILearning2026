my_list = [1, 2, 3,4,5,6]
# Indexing
print("element at the index 0 - ", my_list[0])
print("element at the index 1 - ", my_list[1])
print("element at the index 2 - ", my_list[2])
#negative _index
print(my_list[-1])


#range of indexed
print(my_list[2:5])
print(my_list[:4])
print(my_list[2:])
print(my_list[-4:-1]) #range of negative index
if 2 in my_list:
    print("Yes, 2 is in the fruits list")

# change speciic range values
my_list[2:3] = [10,40]   
print(my_list)
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon","Orange1" ,]
print(thislist)

#Insert items
my_list.insert(2, 40)
print(my_list)

#Append items - add element at end of list
my_list.append(99)
print(my_list)

#To append elements from another list to the current list, use the extend() method.
my_list.extend([101,203])
list_extend = [106,107,108]
my_list.extend(list_extend)
print(my_list)

#Remove list items
my_list.remove(108)
print(my_list)
#remove specific index pop
my_list.pop(6)
print(my_list)
#The del keyword also removes the specified index:
del my_list[7]
print(my_list)

#Loop through th elist items for loop
#print all items in list
for x in my_list:
    print(x)

#loop thru the index number
for i in range(len(my_list)):
  print(my_list[i])  

#loop thru the while
while i < len(thislist):
  print(thislist[i])
  i = i + 1    


# sort list -alphanumeric acending by default
my_list.sort()
print(my_list)
my_list.sort(reverse = True) #descending order
print(my_list)


# reverse order
my_list.reverse()
print(my_list)


# copy list using list and copy method
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)


#join list list3 = list1 + list2 or list.ext

