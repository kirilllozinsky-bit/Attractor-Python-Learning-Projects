products = ['apple','banana','orange', 'mango', 'pineapple', 'peach']
# a = products[0]
# b = products[1]
# c = products[2]
#
# a, b, c = products
# print(products)

# a, b, *other_products = products
# print(a)
# print(b)
# print(other_products)
# print(*products)

# *other_products, a, b = products
# print(other_products, a, b)

# a, *other, b = products
# print(a)
# print(b)
# print(other)

# a, _, b, _, c, _, d, = products
# print(a)
# print(b)
# print(products)

# products_dict = {
#     'apple': 1,
#     'banana': 2,
#     'orange': 3,
#     'mango': 4,
# }
#
# a, b, c, d = products_dict.items()
#
# print(a, b, c, d)
#
# a = list(a)
# print(a)
#
# a = dict([a])
# print(a)

# def summary(a, b):
#     sum = a + b
#     print(sum)
#     return a, b, sum
#
# a, b, result = summary(10, 20)
# print(result)
# print(type(result))

# def positiv_sub(a, b):
#     if a < b:
#         a = len(a)
#         b = len(b)
#
#         return b - a, 'Вторая строка длиннее'
#     elif a > b:
#         return a - b, 'Первая строка длиннее'
#     else:
#         return 0, 'Строки равны'
#
# print(positiv_sub('aaaaaaaaaaaaaaaaaaaa', 'bbbbbbbbbbbbb'))

# def some_func(a, b, c, *args, **kwargs):
#     print(f'{a=}, {b=}, {c=}, {args=} {kwargs=}')
#
# some_func(10, 20, 30, 'hello', 'world', 'how', 'are', 'you', name='John', surname='Smith')

# def print_products(*args):
#     for product in args:
#         print(f'Product: {product}', end=', ')
#
# print_products(*products)

# while True:
#     user_input = input("Enter a product or q for exit: ")
#
#     if user_input == 'q':
#         break
#
#     products.append(user_input)
#
# print(*products)

# def print_products(**products):
#     for product, price in products.items():
#         print(f'{product}: {price}')
#
# products = {
#     'apple': 100,
#     'banana': 200,
#     'orange': 300,
#     'mango': 400,
#     'peach': 500
# }
#
# print_products(**products)
# my_list = [1,2,3,4,5]
#
# def add_some(array, elem):
#     array.append(elem)
#
# add_some(my_list, 5)
# print(my_list)

# name = 'John'
#
# def print_name():
#     name = 'Bob'
#     print(name)
#
# print_name()

# a = 10
# def change_a():
#     global a
#     a = 20
#
# change_a()
# print(a)

# def func(some_list=[]):
#     some_list.append(1)
#     print(some_list)
#
# func()
# func()
# func()
# func()
# func()

def func(some_list=None):
    some_list = some_list or []
    if some_list is None:
        some_list = []
    else:
        some_list = some_list

    some_list.append(1)
    print(some_list)

func()
func()
func()
func()
func()



# def func2(some_int=0):
#     some_int += 1
#     print(some_int)
#
# func2()
# func2()
# func2()
# func2()


