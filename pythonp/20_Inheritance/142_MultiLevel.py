class TestSuite:
    def info(self):
        print("This is G - step 1 ")

class BaseTest(TestSuite):
    def setup(self):
        print("base test - step 2")

class UITest(BaseTest):
    def run(self): 
        self.info();
        self.setup();
        print("Running the TC")

test = UITest()
test.run()        


