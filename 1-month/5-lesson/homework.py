# 1-masala
def sum_all(*args):
    total = 0
    for num in args:
        total += num
    return total

# 2-masala
def multiply_all(*args):
    result = 1
    for num in args:
        result *= num
    return result

# 3-masala
def min_max(*args):
    if not args:
        return None, None
    min_val = max_val = args[0]
    for num in args:
        if num < min_val:
            min_val = num
        if num > max_val:
            max_val = num
    return max_val, min_val

# 4-masala
def join_texts(*args):
    result = ""
    for text in args:
        result += text + " "
    return result.strip()

# 5- masala
def even_odd_split(*args):
    evens = []
    odds = []
    for num in args:
        if num % 2 == 0:
            evens.append(num)
        else:
            odds.append(num)
    return evens, odds

# 6-masala
def average_value(*args):
    if not args:
        return None
    total = 0
    count = 0
    for num in args:
        total += num
        count += 1
    return total / count

# 7-masala
def vowel_consonant_count(*args):
    vowels = "aeiouAEIOU"
    result = {"unli": 0, "undosh": 0}
    for text in args:
        for char in text:
            if char.isalpha():
                if char in vowels:
                    result["unli"] += 1
                else:
                    result["undosh"] += 1
    return result

# 8-masala
def sum_digits_in_parentheses(*args):
    import re
    total = 0
    for text in args:
        matches = re.findall(r'\((\d+)\)', text)
        for number in matches:
            total += int(number)
    return total

# 9-masala

def format_user(**kwargs):
    name = kwargs.get("name", "Noma'lum")
    age = kwargs.get("age", "?")
    city = kwargs.get("city", "?")
    return f"{name}, {age} yosh, {city}"

# 10-masala
def merge_dicts(*args, **kwargs):
    result = {}
    for d in args:
        if isinstance(d, dict):
            result.update(d)
    result.update(kwargs)
    return result

# 11-masala
def filter_by_validation(*args, **kwargs):
    min_value = kwargs.get("min_value", float('-inf'))
    max_value = kwargs.get("max_value", float('inf'))
    return [num for num in args if min_value <= num <= max_value]

# 12-masala
def show_progress(*args):
    total = len(args)
    done = int(total * 0.5)
    return "#" * done + "-" * (total - done)

# 13-masala
def greeting(**kwargs):
    lang = kwargs.get("lang", "uz")
    name = kwargs.get("name", "")
    if lang == "uz":
        return f"Salom {name}" if name else "Salom"
    elif lang == "en":
        return f"Hello {name}" if name else "Hello"
    else:
        return f"Salom {name}" if name else "Salom"