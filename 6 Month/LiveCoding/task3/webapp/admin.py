from multiprocessing.reduction import register
from .models import Book
from django.contrib import admin

# Register your models here.
admin.site.register(Book)

