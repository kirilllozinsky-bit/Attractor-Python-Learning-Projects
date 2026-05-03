products = ['Milk', 'Bread', 'Cheese', 'Chocolate', 'Water']
prices = [10, 5, 20.5, 7.15, 2.99]

print("{:<20} {:>6}".format("Name", "Price"))

for number_from_range in range(len(products)):
    print("{:<20} {:>6.2f}".format(products[number_from_range], prices[number_from_range]))