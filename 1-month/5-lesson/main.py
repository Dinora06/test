def say_welcome(name):
    return "Xush kelibsiz " + str(name)

balance = 120000
name = input("Ismingizni kiriting: ")
print(say_welcome(name))

while True:
    menu = input("Menu: \n1.Balance \n2.Top up \n3.Withdraw \nBirini tanlang: ")

    if menu == "1" or menu == "Balance":
        print(f"Sizning hisobingiz: {balance} \n")
    elif menu == "2" or menu == "Top up":
        money = int(input("Summani kiriting: "))
        print(f"Siz {money} miqdorda hisobingizga qo'shildi. \nSizning hisobingiz: {balance + money} \n")
    elif menu == "3" or menu == "Withdraw":
        minus = int(input("Qancha pul o'tkazmoqchisiz: "))
        print(f"Sizning hisobingizdan {minus} miqdorda pul ayrildi \nSizning hisobingiz: {balance - minus} \n")
    else:
        print("Noto'g'ri raqam yoki amal kiritildi!")
        break