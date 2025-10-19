# Indexing bo‘yicha vazifalar
s = input("Matn kiriting: ")

# 1-masala
print("0-indeks:", s[0])

# 2-masala
print("Oxirgi belgi:", s[-1], "Index:", len(s)-1)

# 3-masala
print("Oxiridan oldingi:", s[-2])

# 4-masala
print("Birinchi + Oxirgi:", s[0] + s[-1])

# 5-masala
i = int(input("Indeks kiriting: "))
if 0 <= i < len(s):
    print("Belgi:", s[i])
else:
    print("Xato")

# 6-masala
print("Har 2-indeksdagi:", s[::2])

# 7-masala
print("Juft indeksdagilar:", ''.join([s[i] for i in range(0, len(s), 2)]))

# 8-masala
for i in range(len(s)):
    print(f"{s[-(i+1)]} -> -{i+1}")

# 9-masala
a = int(input("1-indeks: "))
b = int(input("2-indeks: "))
if a < len(s) and b < len(s):
    l = list(s)
    l[a], l[b] = l[b], l[a]
    print("Yangi satr:", ''.join(l))
else:
    print("Xato indeks")

# 10-masala
print("Teskari:", s[::-1])

# Slicing bo‘yicha vazifalar

s = input("Matn kiriting: ")

# 1-masala
print("3-7:", s[3:8])

# 2-masala
print("Har 3-belgi:", s[::3])

# 3-masala
print("Oxirgi 5:", s[-5:])

# 4-masala
mid = len(s) // 2
print("1-yarim:", s[:mid])
print("2-yarim:", s[mid:])

# 5-masala
password = input("Parol kiriting: ")
print("*" * (len(password) - 4) + password[-4:])

# 6-masala
full_name = input("Ism Familiya kiriting: ")
ism, familiya = full_name.split()
print("Ism:", ism)
print("Familiya:", familiya)

# 7-masala
html = "<p>Salom</p>"
print("Matn:", html[3:-4])

# 8-masala
url = "https://site.com/path"
print("Domain:", url[8:].split("/")[0])

# 9-masala
expr = "(a+b)*(c-d)"
start = expr.find('(')
end = expr.find(')')
print("Qavs ichidagisi:", expr[start+1:end])

# String metodlar bo‘yicha

s = input("Matn kiriting: ")

# 1-masala
print("Upper:", s.upper())

# 2-masala
print("Title:", s.title())

# 3-masala
print("'a' soni:", s.count("a"))

# 4-masala
print("find('x'):", s.find("x"))     # Topilmasa -1
try:
    print("index('x'):", s.index("x")) # Topilmasa xato beradi
except:
    print("index('x') xatolik berdi")

# 5-masala
print("Probelsiz:", s.replace(" ", "_"))

# 6-masala
words = s.split()
print("Ajratilgan:", words)
print("Ulangan:", "|".join(words))

# 7-masala
print("HTTPS bilan boshlanadimi:", s.startswith("https"))
print(".uz bilan tugaydimi:", s.endswith(".uz"))

# 8-masala
print("Tozalangan:", s.strip())

# 9-masala
print("Faqat raqamlardan iboratmi:", s.isdigit())

# Kombinatsiyalangan mashqlar

# 1-masala
s = input("Matn kiriting: ")
print("Palindrommi:", s == s[::-1])

# 2-masala
camel = "HelloWorldTest"
snake = ""
for c in camel:
    if c.isupper():
        snake += "_" + c.lower()
    else:
        snake += c
print("snake_case:", snake.lstrip("_"))

# 3-masala
ip = "192.168.0.1"
print("Teskari IP:", ".".join(ip.split(".")[::-1]))

# 4-masala
bad_words = ["bad", "ugly", "xxx"]
text = "This is a bad and ugly world."
for word in bad_words:
    text = text.replace(word, "***")
print("Tozalangan:", text)

# 5-masala
words = s.split()
longest = max(words, key=len)
print("Eng uzun so‘z:", longest)

# 6-masala
email = input("Email kiriting: ")
print("To‘g‘ri emailmi:", "@" in email and "." in email)

# 7-masala
unli = "aeiouAEIOU"
new_s = ''.join([c for c in s if c not in unli])
print("Unlisiz:", new_s)

# 8-masala
substr = input("Qidirilayotgan substring: ")
print("Necha marta:", s.count(substr))

# 9-masala
s1 = input("1-so‘z: ")
s2 = input("2-so‘z: ")
print("Anagrammi:", sorted(s1) == sorted(s2))