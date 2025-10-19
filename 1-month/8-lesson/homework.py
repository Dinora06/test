#Tuple

# 1. Foydalanuvchidan 5 ta son olib, tuplega joylash
a = int(input("1-son: "))
b = int(input("2-son: "))
c = int(input("3-son: "))
d = int(input("4-son: "))
e = int(input("5-son: "))
sonlar = (a, b, c, d, e)
print("1) Tuple:", sonlar)

# 2. Oxirgi elementni chiqarish
numbers = (4, 7, 1, 8, 3)
print("2) Oxirgi element:", numbers[-1])

# 3. 'banana' necha marta bor
data = ("apple", "banana", "cherry", "banana")
sana = 0
for i in data:
    if i == "banana":
        sana += 1
print("3) banana soni:", sana)

# 4. Indeks 2 dan 4 gacha slicing
values = (10, 20, 30, 40, 50)
print("4) Slicing:", values[2:5])

# 5. Har bir elementni 2 baravar oshirib yangi tuple
t = (5, 10, 15, 20)
yangi = ()
for i in t:
    yangi = yangi + (i * 2,)
print("5) 2 baravar:", yangi)

# 6. Listga o‘tkazib element qo‘shish
t = (3, 6, 9)
lst = list(t)
lst.append(12)
t = tuple(lst)
print("6) Element qo‘shilgan:", t)

# 7. Har bir ismdan “Salom, ism”
names = ("Ali", "Vali", "Sami")
print("7) Salomlar:")
for ism in names:
    print("Salom,", ism)

# 8. Tuple’ni teskari tartibda chiqarish
t = (1, 2, 3, 4, 5)
print("8) Teskari:", t[::-1])

# 9. Tuple yig‘indisi
t = (3, 6, 9)
print("9) Yig'indisi:", sum(t))

# 10. 10 ta tasodifiy sonli tuple
import random
nums = ()
for i in range(10):
    nums = nums + (random.randint(1, 100),)
print("10) Tasodifiy tuple:", nums)

# Set

# 1. Umumiy elementlarni chiqarish
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print("11) Umumiy elementlar:")
for i in set1:
    if i in set2:
        print(i)

# 2. Setlarni birlashtirish
birlashtirilgan = set1.union(set2)
print("12) Birlashtirilgan:", birlashtirilgan)

# 3. set1 dan set2 da yo‘q elementlar
print("13) Faqat set1 da:")
for i in set1:
    if i not in set2:
        print(i)

# 4. Foydalanuvchidan son olib set1 ga qo‘shish
yangi_son = int(input("14) Set1 ga son qo‘shing: "))
set1.add(yangi_son)
print("Yangilangan set1:", set1)

# 5. Tasodifiy elementni olib tashlash
olingan = set1.pop()
print("15) Olingan element:", olingan)
print("Qolgan set1:", set1)

# 6. Foydalanuvchidan 5 ta so‘z olib setga joylash
sozlar = set()
for i in range(5):
    s = input(f"16) {i+1}-so‘z: ")
    sozlar.add(s)
print("Setdagi so‘zlar:", sozlar)

# 7. Har bir harfni alohida chiqarish
harflar = set("yaxshimisiz")
print("17) Harflar:")
for h in harflar:
    print(h)

# 8. Faqat birida bor elementlarni chiqarish
farqli = set1.symmetric_difference(set2)
print("18) Faqat birida bor:", farqli)

# 9. Har bir elementni 3 ga ko‘paytirish
yangi_set = set()
for i in set1:
    yangi_set.add(i * 3)
print("19) 3 baravar:", yangi_set)

# 10. Setlar tengmi?
if set1 == set2:
    print("20) Setlar teng")
else:
    print("20) Setlar teng emas")