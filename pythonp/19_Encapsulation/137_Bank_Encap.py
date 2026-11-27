class Bank:

    def __init__(self,account_number, balance):
        self.balance = balance
        self.__Acct_Number = account_number

    def show_balance(self):
        print("Balace in Account : ", self.balance)

    def deposit(self, amount):
        self.balance = self.balance+amount

    def show_me_account_number(self,is_auth):
        if(is_auth):
            print(self.__Acct_Number)
        else:
            print("Not allowed")   

icici = Bank(9876543210, 3000)
icici.show_balance()
icici.deposit(400)
icici.show_me_account_number(True)
# print(icici.__account_number)
# if you are cashier you can see the a/c becoz of the ecapsulation.
icici.show_me_account_number(True)


               
