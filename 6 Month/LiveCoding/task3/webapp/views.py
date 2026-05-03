from django.shortcuts import render
from .models import Book

# Create your views here.
def get_all_books(request):
    books = Book.objects.all()
    print(books)
    return render(request, 'books.html', context={
        'books': books
    })
