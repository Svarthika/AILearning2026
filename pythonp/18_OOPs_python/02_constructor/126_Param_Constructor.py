class Dog:
    name = None,
    breed = None,
    height =None,
    weight =None,
    race =None

def __init__(self, nameGiven,breedGiven):
        print("param C")
        self.name = nameGiven
        self.breed  = breedGiven

def bark(self):
      print("Barking ->", self.name)

def talk(self):
      print("taking")


chow = Dog("chow", "mastiff")
chow.bark()

desi = Dog("rancho","desi")
desi.bark()
#The key point is that Python does not create a default no-argument constructor if you've defined your own __init__()
# This will not call the Default PARAM, we don't have defalt c
straydog = Dog()

            
