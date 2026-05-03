class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def description_return(self):
        print(f'Width = {self.width}, Height = {self.height}')
        print(f'Perimeter = {self.perimeter()}')
        print(f'Area = {self.area()}')

width = int(input('Enter a width of rectangle: '))
height = int(input('Enter a height of rectangle: '))
user_rectangle = Rectangle(width, height)

user_rectangle.description_return()