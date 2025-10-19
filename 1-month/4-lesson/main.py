def plus(a, b):
    return(a + b)

def minus(a, b):
    return(a - b)

def multiplay(a, b):
    return(a * b)

def divide(a, b):
    return(a / b)

while True:
    a = int(input("1-sonni kiriting:" ))
    b = int(input("2-sonni kiriting: "))
    amal = input("Amalni kiriting(+, -, *, /: ")

    if amal == "+":
        print(f"{a} + {b} = {plus(a, b)}")
    elif amal == "-":
        print(f"{a} - {b} = {minus(a, b)}")
    elif amal == "*":
        print(f"{a} * {b} = {multiplay(a, b)}")
    elif amal == "/":
        print(f"{a} / {b} = {divide(a, b)}")
    else:
        print("Noto'g'ri amal kiritildi")
        break