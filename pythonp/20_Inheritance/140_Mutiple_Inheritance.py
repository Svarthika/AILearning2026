class APITest:
    def api_auth(self):
        print("Authentication API")

class DBTest:
    def db_connect(self):
        print("connecting the DB")

class TestMul(APITest, DBTest):
    def runTc(self):
        self.api_auth()
        self.db_connect()
        print("Test Case running")

tc1 = TestMul()
tc1.runTc()      

