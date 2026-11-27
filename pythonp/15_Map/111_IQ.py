name =["test1", "test2","test3","test4"]

def upper(string):
    return string.upper()

upper_name_list = list(map(upper,name))
print(upper_name_list)