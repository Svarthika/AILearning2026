number = [1,2,3,4,5,6]

def even(n):
    return n%2==0

even_list = list(filter(even,number))
print(even_list)