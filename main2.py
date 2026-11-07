import data_base_main as jsn
class Transition:
    def __init__(self,name):
        self.user=name
        self.dct=jsn.json_read("data_base.json")
        if "user" not in self.dct:
            self.dct["user"]={}
        if name not in self.dct["user"]:
            self.dct["user"][self.user]={"balance":0}
            jsn.json_write("data_base.json",self.dct)
    @staticmethod
    def proverka(int1):
        if not isinstance(int1,(int,float)) or int1<=0:
            raise ValueError("Число должно быть больше 0")
    def get_balance(self):
        return self.dct["user"][self.user]["balance"]
    def deposit(self,amount):
        self.proverka(amount)
        self.dct["user"][self.user]["balance"]+=amount
        jsn.json_write("data_base.json",self.dct)
    def get_money(self,amount):
        self.proverka(amount)
        if amount>self.dct["user"][self.user]["balance"]:
            raise ValueError("Для снятение денег баланс должен быть равен или больше вашего значение")
        self.dct["user"][self.user]["balance"]-=amount
        jsn.json_write("data_base.json",self.dct)