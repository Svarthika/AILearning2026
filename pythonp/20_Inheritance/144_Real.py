class BaseTest:
    def  __init__(self, browser):
        self.brwoser = browser

    def setup(self):
         print("Launching {self.browser}")

class LoginTest(BaseTest):
    def run_test(self):
        self.setup
        print("Running login test")

class signUpTest(BaseTest):
    def run_test(self):
        self.setup
        print("Running the signup Test")

t = LoginTest("chrome")
t.run_test()

t = signUpTest("firefox")
t.run_test() 


 

