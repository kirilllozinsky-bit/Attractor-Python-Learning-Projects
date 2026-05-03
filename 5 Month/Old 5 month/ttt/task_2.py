class Book:
    def __init__(self, title, author=None, year=None):
        self.author = author
        self.title = title
        self.year = year

    def display(self):
        if self.author is None and self.year is None:
            print(f'{self.title:<30}')

        elif self.year is None :
            print(f'{self.title:<30} {self.author:<20}')

        elif self.author is None :
            print(f'{self.title:<30} {"":<20} {self.year:>5}')

        else:
          print(f'{self.title:<30} {self.author:<20} {self.year:>5}')

Books = [
    Book('Title', 'Author', year=2020),
    Book('Title', 'Author'),
    Book('Title', year=2020),
    Book('Title')
]

for book in Books:
    book.display()