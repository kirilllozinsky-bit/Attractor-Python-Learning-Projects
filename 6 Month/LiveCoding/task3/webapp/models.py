from django.db import models

class Book(models.Model):
    title = models.CharField(verbose_name='title', null=False, blank=False, max_length=50)
    author = models.CharField(verbose_name='author', null=False, blank=False, max_length=30)
    published_year = models.CharField(verbose_name='published_year', null=False, blank=False, max_length=100)

    # def __str__(self):
    #     return