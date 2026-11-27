class person:
    #attributes
    name = None
    id = None
    age = None
    email = None
    height = None
    gender = None
    phone_no = None
    address = None


    # Behavriour
    def talk(self):  # self - this , self will be first argument in every behaviour.
        print("I can Talk")

    def sleep(self, name):  # Arg with No Return
        print("I am a Method!!")
        print("Sleep", name)

    def sleep2(self, name):  # Arg with Return
        print("I am a Method!!")
        return None

    def walk(self):
        print("I am walking")
#inside the class it is method  
    def method_walk_return(self):  # No Arg with Return
        return "I am walking"


# outside the class it is function
def function_outside():
    print("Outside")

obj1_ref = person();
obj2_ref = person();
obj3_ref = person();
