g =10 #Global variable

class person:
    i =1 #Instance variable
    def print_info(self):
        l = 10 #local variable
        print(l)

    def talk(self):
        print(self.i)
        print(g)


person1 = person() 
person1.talk()      