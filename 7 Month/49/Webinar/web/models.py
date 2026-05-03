from django.db import models

class Article(models.Model):
    class StatusChoices(models.TextChoices):
        active = 'Активная',
        in_progress = 'В процессе обработки',
        inactive = 'Неактивная',
        banned = 'Забанена',

    title = models.CharField(max_length=100, null=False, blank=False, verbose_name='Заголовок')
    text = models.TextField(max_length=2000, verbose_name='Текст')
    author = models.CharField(max_length=40, verbose_name='Автор', default='Unknown')
    status = models.CharField(max_length=50, choices=StatusChoices.choices)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Время последнего изменения')

    def __str__(self):
        return f"{self.pk}. {self.title} by {self.author}"
        # return f"{self.pk} by {self.author}"




# (venv) PS C:\PythonStudy\6 Month\44\Classwork> python manage.py shell
# 7 objects imported automatically (use -v 2 for details).
#
# Python 3.11.0 (main, Oct 24 2022, 18:26:48) [MSC v.1933 64 bit (AMD64)] on win32
# Type "help", "copyright", "credits" or "license" for more information.
# (InteractiveConsole)
# >>> from web.models import article
# Traceback (most recent call last):
#   File "<console>", line 1, in <module>
# ImportError: cannot import name 'article' from 'web.models' (C:\PythonStudy\6 Month\44\Classwork\web\models.py)
# >>> from web.models import Article
# >>> Article.objects.all
# <bound method BaseManager.all of <django.db.models.manager.Manager object at 0x0000022232B2BC90>>
# >>> Article.objects.all()
# <QuerySet []>
# >>> Article.objects.create(author='Bob Kelse', title='The beauty of life', text='Life is very beautiful')
# <Article: The beauty of life by Bob Kelse>
# >>> Article.objects.all()
# <QuerySet [<Article: The beauty of life by Bob Kelse>]>
# >>> new_article = Article()
# >>> new_article.author = 'Koks'
# >>> new_article.title = 'Life is shit'
# >>> new_article.text = 'Kelso is a liar, live IS SHITT!!!'
# >>> New_article.save()
# Traceback (most recent call last):
#   File "<console>", line 1, in <module>
# NameError: name 'New_article' is not defined
# >>> new_article.save()
# >>> Article.objects.all()
# <QuerySet [<Article: The beauty of life by Bob Kelse>, <Article: Life is shit by Koks>]>
# >>> article = Article.ojects.all()[0]
# Traceback (most recent call last):
#   File "<console>", line 1, in <module>
# AttributeError: type object 'Article' has no attribute 'ojects'
# >>> article = Article.objects.all()[0]
# >>> article
# <Article: The beauty of life by Bob Kelse>
# >>> articloe.title = 'Koks is crying baby'
# Traceback (most recent call last):
#   File "<console>", line 1, in <module>
# NameError: name 'articloe' is not defined
# >>> article.title = 'Koks is crying baby'
# >>> article
# <Article: Koks is crying baby by Bob Kelse>
# >>> article.save()
# >>> article2 = Article.objects.get(pk=2)
# >>> article2
# <Article: Life is shit by Koks>
# >>> Article.objects.create(title='asd', author='Koks', text='asdasdasd')
# <Article: asd by Koks>
# >>> Article.objects.filter(author='Koks')
# <QuerySet [<Article: Life is shit by Koks>, <Article: asd by Koks>]>
# >>>
