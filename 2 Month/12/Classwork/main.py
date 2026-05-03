# list(список) - изменяемый упорядоченный с повторениями [1, 2, 3]
#tuple (кортеж) - не изменяемый упорядорченный с повторениями (1, 2, 3)
#set(множество) - изменяемый, не упордоченный только уникальные значения {1, 2, 3, 4}дубли не запишутся
#frozenset (замороженное множество) - не изменяемый не упордоченный только уникальные значения - frozenset([1, 2, 3])
#dict(словарь) - изменяемый, упордоченный уникальные ключи {'name': 'John', 'age': 30}

# изменяемый или mutable
# можно изменить содержимое после создания
# my_list = [1,2,3]
# my_list.append(4)
# print(my_list)

# незменяемый
# нельзя менять содержимое после названия
# my_tuple = (1, 2, 3)
# my_tuple[0] = 100
# print(my_tuple)

# numbers = [10, 20, 30]
# for number in numbers:
#     print(number)
#
# items = {5, 3, 9, 1}
# for item in items:
#     print(item)

# если вы часто сохряете элементы и редко к ним обращаетесь то лучше юзать список
# если вы что то редко добавляете и часто к чему обращаетесь (берете что то) то лучше словарь

# a = [1, 2, 3]
# print(id(a))
# a.append(4)
# print(id(a))
# #id не меняется с изменяемыми типами данных
#
# x = 10
# print(id(x))
# x += 1
# print(id(x))
#id меняетя так как х удаляется и записывается новое х+1 и сохраняется id старой переменной и новой

# my_string = 'Your order '
# print(id(my_string))
# my_string += 'Samsa with meat'
# print(my_string)

# numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#
#            #0      #1      #2
# names = ['john', 'bob', 'pidr']
#
# t = ([1, 2], 3)
# t[0].append(99)
# print(t)
#
# print(numbers[1])

empty = []
digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
foods = ['eggs', 'bacon', 'bread', 'butter', 'meat', 'milk']
prices = ['ice cream', 15, 'water', 10]

# a = list()
# a = list((1, 2, 3))
#
# print(foods[1])
# print(foods[0])
# print(foods[3])
# print(foods[2])
# print(foods[-1])
#
# i = 1
# print(foods[i])
#
my_string = 'abcde'
# print(my_string[3])

# print(prices[int(input('number: '))])
# print(digits[int(input('number: '))])
# print(foods[0:3])
# print(foods[0:])
# print(foods[:3])
#
# print(foods[1:4:2])
# print(foods[::2])
# print(foods[::-1])
# print(foods[4::-1])

# print(foods)
# foods[1] = 'cheese'
# print(foods)
# foods.append('bacon')
# foods[2:4] = ['pickles', 'cakes']
# print(foods)
#
# print(prices)
# prices[1:4:2] = [10, 20]
# print(prices)

# my_list = [1, 2, 3] + [4, 5, 6]
# print(my_list)
#
# my_list2 = my_list * 3
# print(my_list2)
#
# print('pie' in foods)
# print('pie' not in foods)
# print(len(foods))
# foods.append('potato')
# foods.extend(['cola', 'pepsi', 'another'])
# print(foods)

a = {1, 2, 3}