# homework

from collections import Counter

# 1. Ikki dictdagi bir xil kalitlar uchun qiymatlarni qo‘shish
d1 = {'a': 10, 'b': 20}
d2 = {'a': 5, 'b': 15, 'c': 30}
sum_dict = {k: d1.get(k, 0) + d2.get(k, 0) for k in set(d1) | set(d2)}

# 2. Nested dictdan ma’lum bir kalit bo‘yicha barcha qiymatlarni yig‘ish
nested = {'item1': {'price': 10}, 'item2': {'price': 20}}
total_price = sum(v['price'] for v in nested.values())

# 3. Har bir mahsulot uchun narx * miqdor
products = {'olma': {'narx': 5, 'miqdor': 10}, 'banan': {'narx': 3, 'miqdor': 7}}
amounts = {k: v['narx'] * v['miqdor'] for k, v in products.items()}

# 4. Qiymatlar bo‘yicha kamayish tartibida dict
d4 = {'a': 3, 'b': 1, 'c': 5}
sorted_by_value = dict(sorted(d4.items(), key=lambda x: x[1], reverse=True))

# 5. Qiymati None bo‘lganlarni olib tashlash
d5 = {'a': 1, 'b': None, 'c': 3}
no_none = {k: v for k, v in d5.items() if v is not None}

# 6. Listdagi qiymatlar o‘rtachasini hisoblash
d6 = {'a': [1, 2, 3], 'b': [4, 5]}
averages = {k: sum(v)/len(v) for k, v in d6.items()}
