# 1-masala
nums = []
for _ in range(5):
    num = int(input("Son kiriting: "))
    nums.append(num)
print("Boshlang'ich ro'yxat:", nums)

# 2-masala
new_item = int(input("Yangi element kiriting (append uchun): "))
nums.append(new_item)
print("Append qilingan ro'yxat:", nums)

# 3-masala
a = [1, 2, 3]
b = [4, 5, 6]
a.extend(b)
print("Extend qilingan ro'yxat:", a)

# 4-masala
a.insert(2, "python")
print("Insert qilingan ro'yxat:", a)

# 5-masala
val = int(input("Ro'yxatdan o‘chirmoqchi bo‘lgan qiymatni kiriting: "))
if val in nums:
    nums.remove(val)
    print("Remove qilgandan keyingi ro'yxat:", nums)
else:
    print("Qiymat ro'yxatda topilmadi")

# 6-masala
oxirgi = nums.pop()
print("Oxirgi element:", oxirgi)
print("Pop qilingan ro'yxat:", nums)

# 7-masala
nums.clear()
print("Tozalangan ro'yxat:", nums)

# 8-masala
fruits = ['banana', 'apple', 'cherry', 'apple']
print("Apple indeksda:", fruits.index('apple'))

# 9-masala
numbers = [0, 1, 0, 2, 0, 3, 4]
print("0 necha marta:", numbers.count(0))

# 10-masala
numbers.reverse()
print("Teskari ro'yxat:", numbers)

# 11-masala
import random
r_nums = [random.randint(1, 100) for _ in range(10)]
r_nums.sort()
print("Saralangan sonlar:", r_nums)

# 12-masala
words = ['apple', 'banana', 'cherry', 'date']
words.sort(reverse=True)
print("Kamayish tartibida:", words)

# 13. copy()
original = [1, 2, 3]
copied = original.copy()
original.append(4)
copied.append(100)
print("Original:", original)
print("Copy:", copied)

# 14. len()
print("Ro'yxat uzunligi:", len(original))

# 15. sum()
print("Yig'indi:", sum(original))

# 16. max()/min()
print("Eng katta:", max(original))
print("Eng kichik:", min(original))

# 17. Slicing – birinchi 3 element
print("Birinchi 3:", original[:3])

# 18. Slicing – oxirgi 3 element
print("Oxirgi 3:", original[-3:])

# 19. Slicing – har ikkinchi element
print("Har 2-element:", original[::2])

# 20. Slicing – teskari nusxa
print("Teskari nusxa:", original[::-1])

# 21. Indexing – element almashtirish
original[1] = "changed"
print("Element almashtirilgan:", original)

# 22. for loop – chop etish
print("Indeks va element:")
for i in range(len(original)):
    print(f"Index {i}: {original[i]}")

# 23. enumerate() ishlatish
print("Enumerate orqali:")
for i, val in enumerate(original):
    print((i, val))

# 24. Filter – musbat sonlar
nums2 = [-5, 3, -2, 8, 0, -1]
positive = list(filter(lambda x: x > 0, nums2))
print("Musbat sonlar:", positive)

# 25. Map – kvadratlar
squared = list(map(lambda x: x**2, nums2))
print("Kvadratlar:", squared)

# 26. in operator
check = int(input("Qaysi sonni tekshiramiz: "))
if check in nums2:
    print(check, "ro'yxatda mavjud")
else:
    print(check, "ro'yxatda yo'q")

# 27. zip() bilan juftliklar
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
zipped = list(zip(list1, list2))
print("Zip qilingan juftliklar:", zipped)
