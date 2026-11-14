mytuple = ("apple", "banana", "cherry","orange", "kiwi", "melon", "mango")
print(mytuple[1])
print(mytuple[-1])
print(mytuple[2:5])
print(mytuple[:4])
print(mytuple[2:])
print(mytuple[-4:-1])
if "apple" in mytuple:
  print("Yes, 'apple' is in the fruits tuple")

  #to update tuple convert to list and update
  mylist = list(mytuple)
  mylist[3] = "berry"
  mylist.append("gauva")
  mylist.remove("kiwi")
  mytuple= tuple(mylist)
  print(mytuple)

  #add tuple to tuple
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
del thistuple #delete the tuple complete;y

#unpack tuples
fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)

#If the
#  number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list:#
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")

(green, yellow, *red) = fruits

print(green)
print(yellow)
print(red)


#loop tuples
for x in fruits:
  print(x)
#while loop
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1