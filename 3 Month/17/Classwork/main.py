#file opening models:

#r - red - chteniye

#w - write - zapis. esli file yzhe suchestvyet to togda mi ochishayem etot file, esli ego net to sozdayem
#x - exclusive - zapis. esli file suchetvyet to mi polychim oshibku
#a -append - zapis. esli file syshestvyet to mi dobavim dannye v ego konec

#b - binary - dvoichniy. file chitayetsya kak posledovatelnost bite
#t - text - textoviy format. soderzhimoe kodiryetsya i dekodiryetsya kak text

#+ (dobavlyaetsya k - r, w,x,a,) - rachirennyi - odnovremenno i chteniye i zapis

# file = open("test.txt", )
# print(file.read())
#print(file.readline())
#print(file.readline())
#print(file.readlines())
#file.close()

# file = open("test.txt", 'w' )
# file.writelines(["hello\n", "world\n", "my name is jeff\n"])
# file.close()
#
# file = open("test.txt", 'a')
# file.write('peaches - 1200\n')
# file.close()

# file = open("test.txt", 'r')
# print(file.tell())
# print(file.read())
# print(file.tell())
# file.seek(7)
# print(file.tell())
# print(file.read())
# print(file.tell())
# file.close()

# file = open("test.txt", "r")
#
# for line in file.readlines():
#     line = line.strip()
#
#     # print(type(line.split(', ')))
#     name, price = line.split(', ')
#     print(f'| {name:15} - {price:>15} |')
#
# print('*' * 37)
# file.close()

# with open('test.txt', 'r') as file:

# def greetings(name):
#     print(f'Hello {name}')
#
# greetings('jack')

data = [1, 2, 3, 4]
# new_data = map(lambda x: x * 2, data)
# print(list(new_data))

# def tripled (num):
#     return num * 3
#
# new_data = map(tripled, data)
# print(list(new_data))
#
# add_even = map(lambda x: 'even' if x % 2 == 0 else 'odd', data)

# my_list = []
# for i in data:
#     if i % 2 == 0:
#         my_list.append('even')
#     elif i % 2 != 0:
#         my_list.append('odd')
#     else:
#         my_list.append('error')

# print(list(add_even))

# for i in data:
#     i = i * 2

# products = ['bread', 'milk', 'apples', 'oranges', 'fish' ]
# print(sorted(products))
# print(products)

# (products.sort())
# print(products)

products = {
    'bread': 10,
    'milk': 30,
    'apples': 20
}

# print(sorted(products))
sorted_products_items = sorted(products.items(), key=lambda i: i[1])
print(sorted_products_items)
print(dict(sorted_products_items))