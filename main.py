import data_base_main as jsn
def prover(i):
    return i>0
def main():
    name=input("Введите имя:")
    while True:
        try:
            a=jsn.json_read()
            if "user" not in a:
                a["user"]={}
            if name not in a["user"]:
                a["user"][name]={"balance":0}
                jsn.json_write(a)
            choise=int(input("выберите операцию\n1-проверить счет\n2-добавить средства\n3-вывести деньги\n4-конец\n"))
            if choise==1:
                print(a["user"][name]["balance"])
            elif choise==2:
                money=int(input("сколько хотите добавить:"))
                a["user"][name]["balance"]+=money
                jsn.json_write(a)
            elif choise==3:
                money=int(input("сколько хотите вывести:"))
                a["user"][name]["balance"]-=money
                jsn.json_write(a)
            elif choise==4:
                print("конец")
                break
            else:
                print("неправильный выбор")
        except ValueError:
            print("Сумма неправильно введено")
            
            
main()