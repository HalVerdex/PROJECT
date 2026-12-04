from main2 import Transition
from logging import write_log
def main():
    name=input("введите имя баланса:")
    obj_name=Transition(name)
    while True:
        try:
            choise=int(input("выберие операцию:\n1-проверить баланс\n2-депозит\n3-вывести деньги\n4-конец\n"))
            if choise==1:
                print(obj_name.get_balance())
                write_log(name,f"get_balance")
            elif choise==2:
                money=int(input("введите сумму депозита:"))
                obj_name.deposit((money))
                write_log(name,f"deposit:{money}")
            elif choise==3:
                money=int(input("введите сумму снятие:"))
                obj_name.get_money(money)
                write_log(name,f"get_money:{money}")
            elif choise==4:
                break
            else:
                print("только в дипазоне 1-4")
        except ValueError as e:
            print(e)
        
main()