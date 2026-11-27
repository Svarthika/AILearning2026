class MathClass:
    def add(self, a, b):
        return a+b

    def add(self,a,b,c=10):
        return a+b+c 


objref= MathClass()
print(objref.add(3,4))
print(objref.add(4,5,6)) 
       