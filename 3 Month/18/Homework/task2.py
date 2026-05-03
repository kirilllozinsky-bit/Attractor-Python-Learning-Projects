class Book:
    def __init__(self, title, author=None, birth_year=None):
        self.title = title
        self.author = author or ''
        self.birth_year = birth_year or ''

    def display(self):
        print(f'{self.title:<30} {self.author:<20} {self.birth_year:>5}')

title = input(str('Enter a title of book: '))
author = input(str('Enter a author of book: '))
birth_year = input(str('Enter a birth year of book: '))

normal_book_print = Book(title, author, birth_year)
print('\nBook with author and year')
normal_book_print.display()

without_author_book_print = Book(title, birth_year=birth_year)
print('\nBook without author')
without_author_book_print.display()

without_year_book_print = Book(title, author=author)
print('\nBook without year')
without_year_book_print.display()
