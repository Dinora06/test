# # 1-masala
# def greet_user():
#     name = input("Ismingizni kiriting: ")
#     print(f"Salom, {name}!")
#
# # 2-masala
# def print_1_to_10():
#     for i in range(1, 11):
#         print(i)
#
# # 3-masala
# def sum_three_numbers():
#     a = int(input("1-son: "))
#     b = int(input("2-son: "))
#     c = int(input("3-son: "))
#     print("Yig'indi:", a + b + c)
#
# # 4-masala
# def print_10_to_1():
#     for i in range(10, 0, -1):
#         print(i)
#
# # 5-masala
# def check_password_length():
#     password = input("Parolni kiriting: ")
#     if len(password) < 8:
#         print("Xatolik: parol juda qisqa!")
#     else:
#         print("Parol qabul qilindi.")
#
# # 6-masala
# def print_letters():
#     letters = ['a', 'b', 'c', 'd', 'e']
#     for letter in letters:
#         print(letter)
#
# # 7-masala
# def to_uppercase():
#     text = input("Matn kiriting: ")
#     print(text.upper())
#
# # 8-masala
# def reverse_text():
#     text = input("Matn kiriting: ")
#     for char in reversed(text):
#         print(char)
#
# # 9-masala
# def square_number():
#     num = int(input("Son kiriting: "))
#     print("Kvadrat:", num ** 2)
#
# # 10-masala
# def average_of_two():
#     a = float(input("1-son: "))
#     b = float(input("2-son: "))
#     print("O'rtacha:", (a + b) / 2)
#
# # 11-masala
# def sum_even_1_to_100():
#     total = sum(i for i in range(1, 101) if i % 2 == 0)
#     print("Juft sonlar yig'indisi:", total)
#
# # 12-masala
# def is_prime():
#     num = int(input("Son kiriting: "))
#     if num < 2:
#         print("Tub emas")
#         return
#     for i in range(2, int(num**0.5)+1):
#         if num % i == 0:
#             print("Tub emas")
#             return
#     print("Tub son")
#
# # 13-masala
# def multiply_two_numbers():
#     a = int(input("1-son: "))
#     b = int(input("2-son: "))
#     print("Ko‘paytma:", a * b)
#
# # 14-masala
# def input_names():
#     names = []
#     for i in range(5):
#         name = input(f"{i+1}-ism: ")
#         names.append(name)
#     print("Ismlar ro'yxati:", names)
#
# # 15-masala
# def repeat_sentence():
#     for _ in range(10):
#         print("Men Python o‘rganyapman")
#
# # 16-masala
# def max_number():
#     n = int(input("Nechta son kiritasiz? "))
#     numbers = []
#     for _ in range(n):
#         num = int(input("Son kiriting: "))
#         numbers.append(num)
#     print("Eng katta son:", max(numbers))
#
# # 17-masala
# def average_grades():
#     total = 0
#     for i in range(5):
#         grade = float(input(f"{i+1}-baho: "))
#         total += grade
#     print("O'rtacha baho:", total / 5)
#
# # 18-masala
# def multiples_of_3():
#     for i in range(1, 21):
#         if i % 3 == 0:
#             print(i)
#
# # 19-masala
# def is_leap_year():
#     year = int(input("Yilni kiriting: "))
#     if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#         print("Kabisa yili")
#     else:
#         print("Kabisa yili emas")
#
# # 20-masala
# def correct_password():
#     correct = "12345678"
#     while True:
#         password = input("Parolni kiriting: ")
#         if password == correct:
#             print("Parol to'g'ri!")
#             break
#         else:
#             print("Noto‘g‘ri parol, qaytadan urinib ko‘ring.")
#
# # 21-masala
# def check_number():
#     num = float(input("Son kiriting: "))
#     if num > 0:
#         print("Musbat")
#     elif num < 0:
#         print("Manfiy")
#     else:
#         print("Nol")

# Masala
# def palindrome_text():
#     word = input("Matn kiriting: ")
#     if word == word[::-1]:
#         return True
#     else:
#         False
#
# print(palindrome_text())