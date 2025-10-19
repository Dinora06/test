# tuple va set farqi
from operator import index

# tuple da index va slicing bo'ladi ya'ni ishlidi

# set da esa bular ishlamidi error beradi


# my_list = ("Hello", "World", 1, 2, 3)
# print(len(my_list))

# my_tuple = ("apple", "banana", "cherry")
#
# print(my_tuple[1])

# my_tuple = [1, 2, 3, 4, 5]
#
# print(my_tuple[1:4:1])

my_tuple = ("Hello", 5, 7, 2, "bro", "dude")

numbers = tuple(x for x in my_tuple if isinstance(x, (int ,float)))
print(sum(numbers))