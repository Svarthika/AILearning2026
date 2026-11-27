set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2)
print(set1|set2)
print(set3)

#Join multiple sets 
set5 = set1.union(set2,set3)
print(set1|set2|set3)

#join set with other data types like list or tuple
x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)

#update inserts all items of one set to another
set1.update(set2)
print(set1)

#intersection() method will return a new set, that only contains the items that are present in both sets.
print("=========")
set4 = set1.intersection(set3)
print(set4)


#& instead of intersection()
print(set1 & set3)

#intersection_update() method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set1.intersection_update(set2)

print(set1)