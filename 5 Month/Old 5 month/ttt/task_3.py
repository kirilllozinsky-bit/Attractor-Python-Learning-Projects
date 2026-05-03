from task_2 import Book

class Library:
    def __init__ (self, library_name, books=None):
        self.library_name = library_name
        self.books = books if books is not None else []

    def list(self):
        print(f'{self.library_name}\n{"Title":<30} {"Author":<20} {"year":>5}')
        print('-' * 60)
        for book in self.books:
            book.display()

    def add(self, book):
        self.books.append(book)

    # def filter(self, title=None, author=None, year=None):
    #     book_filter = input('Enter title, author, or year: ')
    #
    #     if book_filter == '':
    #         return self.books

    book1 = Book('Alan po', 'pidor', '2025')
    add.Library(book1)