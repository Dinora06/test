import math

# 1. Student - full_name
class Student1:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

s1 = Student1("Ali", "Karimov")
s1.full_name = s1.first_name + " " + s1.last_name
print("1:", s1.full_name)

# 2. Product - total
class Product1:
    def __init__(self, price, quantity):
        self.price = price
        self.quantity = quantity

p1 = Product1(15000, 3)
p1.total = p1.price * p1.quantity
print("2:", p1.total)

# 3. Student - average grade
class Student2:
    def __init__(self, g1, g2, g3):
        self.grade1 = g1
        self.grade2 = g2
        self.grade3 = g3

s2 = Student2(80, 90, 85)
s2.average_grade = (s2.grade1 + s2.grade2 + s2.grade3) / 3
print("3:", s2.average_grade)

# 4. Point - distance
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

pt1 = Point(2, 3)
pt2 = Point(7, 7)
distance = math.sqrt((pt2.x - pt1.x)**2 + (pt2.y - pt1.y)**2)
print("4:", distance)

# 5. Employee - richest
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

employees = [
    Employee("Ali", 6000),
    Employee("Vali", 5000),
    Employee("Sami", 4500),
    Employee("Lola", 5500),
    Employee("Olim", 4000)
]
richest_emp = max(employees, key=lambda e: e.salary)
richest_emp.richest = True
print("5:", richest_emp.name, richest_emp.richest)

# 7. Candidate - passed
class Candidate:
    def __init__(self, name, s1, s2, s3):
        self.name = name
        self.score1 = s1
        self.score2 = s2
        self.score3 = s3

cand = Candidate("Dilshod", 80, 70, 65)
total_score = cand.score1 + cand.score2 + cand.score3
cand.passed = total_score > 210
print("7:", cand.passed)

# 8. Product - samsung count
class Product2:
    def __init__(self, brand):
        self.brand = brand

products2 = [Product2("Samsung"), Product2("LG"), Product2("Samsung")]
samsung_count = sum(1 for p in products2 if p.brand == "Samsung")
print("8:", samsung_count)

# 10. User - joined in 2023
class User1:
    def __init__(self, username, email, join_year):
        self.username = username
        self.email = email
        self.join_year = join_year

users1 = [User1("a", "a@mail.com", 2023), User1("b", "b@mail.com", 2022), User1("c", "c@mail.com", 2023)]
joined_2023 = [u.username for u in users1 if u.join_year == 2023]
print("10:", joined_2023)

# 11. Flight - shortest
class Flight:
    def __init__(self, from_city, to_city, duration):
        self.from_city = from_city
        self.to_city = to_city
        self.duration = duration

flights = [Flight("Tashkent", "NY", 12), Flight("Tashkent", "Dubai", 5), Flight("Tashkent", "Seoul", 8)]
shortest = min(flights, key=lambda f: f.duration)
print("11:", shortest.to_city)

# 13. Book - is_classic
class Book:
    def __init__(self, title, year):
        self.title = title
        self.year = year

b1 = Book("History", 1995)
b1.is_classic = b1.year < 2000
print("13:", b1.is_classic)

# 14. Student - max/min grade
class Student3:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

s3 = Student3("Lola", [90, 85, 72])
print("14:", max(s3.grades), min(s3.grades))

# 15. Phone - uzmobile
class Phone:
    def __init__(self, model, number):
        self.model = model
        self.number = number

ph = Phone("Samsung", "909012345")
ph.uzmobile = ph.number.startswith("90") or ph.number.startswith("91")
print("15:", ph.uzmobile)

# 16. Product - expensive > 10000
class Product3:
    def __init__(self, price):
        self.price = price

products3 = [Product3(9500), Product3(12000), Product3(18000)]
expensive = [p for p in products3 if p.price > 10000]
print("16:", len(expensive))

# 17. Weather - hot_and_dry
class Weather:
    def __init__(self, city, temp, humidity):
        self.city = city
        self.temp = temp
        self.humidity = humidity

w = Weather("Tashkent", 34, 40)
w.hot_and_dry = w.temp > 30 and w.humidity < 50
print("17:", w.hot_and_dry)

# 19. Order - total_price
class Order:
    def __init__(self, price):
        self.price = price

o = Order(100)
o.delivery_fee = o.price * 0.1
o.total_price = o.price + o.delivery_fee
print("19:", o.total_price)

# 20. User - inactive count
class User2:
    def __init__(self, username, active):
        self.username = username
        self.active = active

users2 = [User2("Ali", False), User2("Vali", True), User2("Sami", False)]
inactive_count = sum(1 for u in users2 if not u.active)
print("20:", inactive_count)

# 21. Person - age
class Person:
    def __init__(self, name, birth_year):
        self.name = name
        self.birth_year = birth_year

p = Person("Ali", 2000)
p.age = 2025 - p.birth_year
print("21:", p.age)

# 23. Shop - most products
class Shop:
    def __init__(self, name, products_count):
        self.name = name
        self.products_count = products_count

shops = [Shop("A", 100), Shop("B", 120), Shop("C", 110)]
most_products = max(shops, key=lambda s: s.products_count)
print("23:", most_products.name)

# 24. Dog - age > 3
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

dogs = [Dog("Rex", 4), Dog("Tuzik", 2)]
older_dogs = [d.name for d in dogs if d.age > 3]
print("24:", older_dogs)

# 25. Student - youngest
class Student4:
    def __init__(self, name, age):
        self.name = name
        self.age = age

students4 = [Student4("Ali", 20), Student4("Vali", 18), Student4("Lola", 22), Student4("Sami", 21), Student4("Olim", 19)]
youngest = min(students4, key=lambda s: s.age)
print("25:", youngest.name)

# 26. Laptop - light and cheap
class Laptop:
    def __init__(self, brand, price, weight):
        self.brand = brand
        self.price = price
        self.weight = weight

l = Laptop("Acer", 900, 1.3)
l.light_and_cheap = l.price < 1000 and l.weight < 1.5
print("26:", l.light_and_cheap)

# 28. Ball - volume
class Ball:
    def __init__(self, radius):
        self.radius = radius

b = Ball(3)
b.volume = (4/3) * math.pi * (b.radius ** 3)
print("28:", round(b.volume, 2))

# 29. House - avg area
class House:
    def __init__(self, rooms, area):
        self.rooms = rooms
        self.area = area

h = House(4, 200)
avg_area = h.area / h.rooms
print("29:", avg_area)

# 30. Worker - salary
class Worker:
    def __init__(self, name, worked_hours, rate):
        self.name = name
        self.worked_hours = worked_hours
        self.rate = rate

w = Worker("Ali", 160, 5)
w.salary = w.worked_hours * w.rate
print("30:", w.salary)
