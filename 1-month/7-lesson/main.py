# 1-masala
numbers = list(range(1, 11))
print(sum(numbers))

# 2-masala
a = list(range(1, 11))
even = []

for i in a:
    if i % 2 == 0:
        even.append(i)

print("Juft sonlar:", even)

# 3-masala
langs = ['python', 'C++', 'java']
upper_langs = [i.upper()
for i in langs]
print("Upper bilan yozilgan so‘zlar:", upper_langs)

# 4-masala
my_list = [5, 1, 4, 2, 3]

my_list.sort()

print("Tartiblangan: ", my_list)

# 5-masala
nums = []

for i in range(5):
    num = int(input("Son kiriting: "))
    nums.append(num)

max_value = max(nums)
max_index = nums.index(max_value)

print("Eng katta:", max_value, "Indeks:", max_index)

# 6-masala
letters = ['a', 'b', 'c']
letters.insert(1, 'z')
print("Insert qilingan:", letters)

# 7-masala
a = [ 1, 2, 3 ]
b = a[::-1]
print( "a:", a)
print( "b teskari:", b)

# 8-masala
numbers = [3, 1, 4, 1, 5, 9]
print("1 soni necha marta:", numbers.count(1))

# 9-masala
x = [1, 2, 3, 4, 5, 6]
x.extend([7, 8, 9])
print("Extend qilingan:", x)

# 10-masala
nums = [10, 20, 30, 40]
last = nums.pop()
print("Oxirgi element:", last)

# 11-masala
nums = [0, 1, 2, 3, 4, 5]
print("Kesma:", nums[2:5])

# 12-masala
sentence = input("Gap kiriting: ")
words = sentence.split()
print("Oxirgi so‘z:", words[-1])

# 13-masala
nums = [1, 2, 3, 4, 5]
print("Juft indeksdagilar:", nums[::2])

# 14-masala
lst = ['foo', 'bar', 'baz']
for i, val in enumerate(lst):
    print(i, val)

# 15-masala
nums = [3, 6, 9]
squares = [x**2 for x in nums]
print("Kvadratlari:", squares)

# 16-masala
nums = [1, 2, 3, 4]
nums.clear()
print("Length:", len(nums))

# 17-masala
nums = [4, 2, 7, 2, 9]
print("Birinchi 2 indeksi:", nums.index(2))  # 1

# 18-masala
pir = [x for x in range(1, 21) if x % 3 == 0]
print("3 ga karralilar:", pir)  # [3, 6, 9, 12, 15, 18]

# 19-masala
a = [1, 2, 3]
b = [4, 5, 6]
zipped = list(zip(a, b))
print("Zip natija:", zipped)

# 20-masala
numbers = [1, 2, 3, 4, 5]
result = []
count = 0
for x in numbers:
    count += x
    result.append(count)