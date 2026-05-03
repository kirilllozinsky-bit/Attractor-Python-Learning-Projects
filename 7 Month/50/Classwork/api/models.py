from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=100, null=False, blank=False, verbose_name='Заголовок')
    text = models.TextField(max_length=2000, verbose_name='Текст')
    author = models.CharField(max_length=40, verbose_name='Автор', default='Unknown')
    type = models.CharField(max_length=40, verbose_name='Тип', default='Documentary')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Время последнего изменения')

    def __str__(self):
        return f"{self.title} by {self.author}"
        # return f"{self.pk} by {self.author}"



