my_dict1 = {
    "name": "Aman",
    "age": 40,
    "role": "sdet",
    "exp": 3
}

print(my_dict1)
print(my_dict1["age"])
print(my_dict1["role"])

my_dict1["role"] = "manual tester"
print(my_dict1)

del my_dict1["age"]
print(my_dict1)

for key,value in my_dict1.items():
    print(key,value)

print("age" in my_dict1)
print("role" in my_dict1)    