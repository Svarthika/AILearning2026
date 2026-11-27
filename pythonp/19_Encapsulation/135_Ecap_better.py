class family:

   def __init__(self):
      self.public_father = "shanker"
      self._protected_mother = "varthi"
      self.__private_baby = "Ira"

   def nany(self):
      self.__private_yogesh_private = "345" 

   def mother(self):
      print(self.__private_baby) 

   def wife(self):
      print(self.__private_baby)


obj_ref = family()
obj_ref.mother()
obj_ref.wife()
print(obj_ref.__private_baby)
           