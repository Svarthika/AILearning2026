class BaseTest:
    driver = "chrome"
    __driver2 = "firefox"

    def setup(self):
        print("Base is setup!")


class LoginTest(BaseTest):

    def runTc(self):
        self.setup()
        print("Running TC")

tc1 = LoginTest()
tc1.runTc()
