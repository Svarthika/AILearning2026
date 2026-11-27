class Calc:
    a = None
    b =  None
    def sum(self,a,b):
        return a+b
    def sub(self, a, b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b

a = float(input("enter a"))    
b = float(input("Enter b"))

my_cal = Calc()
print(my_cal.sum(a,b))
print(my_cal.sub(a,b))
print(my_cal.mul(a,b))
print(my_cal.div(a,b))


            


    
