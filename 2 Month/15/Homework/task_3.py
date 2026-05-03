from task2 import Book

class Library:
    def init(self, library_name, books):
        self.library_name = library_name
        self.books = books

    def list(self):
        for book in self.books:
            print(book.display())

    # def filter(self, title=None, author=None, year=None):
    #     book_filter = input('Enter title, author, or year: ')
    #
    #     if book_filter == '':
    #         return self.books