def check_card(card_number):
    card_number = card_number.replace(" ", "")
    if len(card_number) == 16 and card_number.startwith("5614") is True:
        return "Uzcard kartasi, xush kelibsiz"
    return

card_number = int(input("Karta raqamingizni kiriting: "))
print(check_card(card_number))