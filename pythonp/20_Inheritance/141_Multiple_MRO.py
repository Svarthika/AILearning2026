class father1:
    def money(self):
        print("F1 Money")


class father2:
    def money(self):
        print("F2 Money")

class child(father1, father2):
    def give_money(self):
        self.money()
        print("son")

c = child()
c.give_money()        
