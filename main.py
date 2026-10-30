def prover(i):
    return i>=0
class User:
    def __init__(self,name):
        self.name=name
        self.__balance=0
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self,new):
        if prover(new):
            self.__balance=new
class Transition:
    def __init__(self,name):
        self.user=User(name)
    def get_balance(self):
        return f"у {self.user.name} {self.user.balance} денег"
    def deposit(self,money):
        if prover(money):
            self.user.balance+=money
            return f"{self.user.name} пополнил баланс на {money}"
        return "No"
    def get_money(self,money):
        if prover(money) and money<self.user.balance:
            self.user.balance-=money
            print(f"{self.user.name} снял {money}")
        return f"осталось {self.user.balance}"
        
        
def main():
    name=input("Введите имя:")
    obj=Transition(name)
    while True:
        choise=int(input("выберите операцию\n1-проверить счет\n2-добавить средства\n3-вывести деньги\n4-конец\n"))
        if choise==1:
            print(obj.get_balance())
        elif choise==2:
            money=int(input("сколько хотите добавить:"))
            print(obj.deposit(money))
        elif choise==3:
            money=int(input("сколько хотите вывести:"))
            print(obj.get_money(money))
        elif choise==4:
            print("конец")
            break
        else:
            print("неправильный выбор")
            
            
main()