import random

databota="08.12.2026"
start=input("/start?  Y/N")
name=["Diktor","Bot","Asistent"]
random_name=random.choice(name)

def Nummerdef (nummer):
    nummeranswer=0
    if nummer > nummeranswer:
        while nummeranswer <= nummer:
            print(nummeranswer)
            nummeranswer +=1
    elif nummer < nummeranswer:
        while nummeranswer >= nummer:
            print(nummeranswer)
            nummeranswer -=1
def Calkulator(remainder3,remainder5,remainder7):
            age=(remainder3 * 70 + remainder5 * 21 + remainder7 * 15) % 105
            return age
def Fragen ():
    print("Вопросс 1 \n сколько стран в мире? \n1. 195 \n2.150 \n3.215")
    while True:
        antwort=int(input("Ваш Номер ответа:"))
        if antwort == 1:
            print("Congratulations, have a nice day!")
            break
        elif 2 or 3:
            print("Please, try again.")



if start=="Y":
    print("Hello! My name is",random_name )
    print(databota)
    name_user=input(str("Please, remind me your name:"))
    print("What a great name you have",name_user)
else:
    print("Error")


###

while True:
    comand=input(">")
    if comand=="stop":
        break
    elif comand=="rename":
        name_user=input("your newe name ")
    elif comand=="rendata":
        databota=int(input("new data ##.##.#### "))
    elif comand=="myname":
        print(name_user)
    elif comand== "renamebot":
        name=input("Newe name bota ")
    elif comand== "namebota":
        print(name)
    elif comand == "age":
        remainder3=float(input("Разделите ваш возраст на 3 и введите остаток "))
        remainder5=float(input("Разделите ваш возраст на 5 и введите остаток"))
        remainder7=float(input("Разделите ваш возраст на 7 и введите остаток"))
        age = Calkulator(remainder3,remainder5,remainder7)
        name_user=age
        print(age)
    elif comand == "nummer":
        nummer=int(input("Введите ваше ЦЕЛОЕ число от -100 до + 100:"))
        Nummerdef(nummer)
        print("Ваше число=",nummer)
    elif comand =="test":
        Fragen()
    elif comand== "hellp":
        print("\nstop что бы остановить бота\nrename что бы поменять свое имя\nrendata что бы поменять дату создания бота\nmyname что бы узнать свое имя\nrenamebot что бы дать боту новое имя\nnamebota что бы узнать имя бота\nage что бы узнать свой возраст\nnummerчто бы бот посчитал до вашего числа\ntest что бы пройти тест ")
    else:
        print("Error")


