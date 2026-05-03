from django.db import models
from django.db.models import Q, CASCADE
from django.contrib.auth import get_user_model

class Article(models.Model):
    class StatusChoices(models.TextChoices):
        active = "Активный",
        in_progress = "В процессе",
        inactive = "Неактивен",

    title = models.CharField(max_length=100)
    text = models.TextField(max_length=2000)
    author = models.ForeignKey(get_user_model(),
                               verbose_name='Автор',
                               on_delete=CASCADE,
                               related_name='articles')

    status = models.CharField(max_length=50,
                              choices=StatusChoices.choices)
    # tags_old = models.ManyToManyField('api.Tag', related_name='articles_old', blank=True, through='api.ArticleTag')
    tags = models.ManyToManyField('api.Tag', related_name='articles')

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.id} by {self.title}"
        # return f"{self.pk} by {self.author}"

class Comment(models.Model):
    article = models.ForeignKey(Article,
                                on_delete=models.CASCADE,
                                related_name='comments',
                                verbose_name='Статья')
    text = models.TextField(max_length=400, verbose_name='Текст')
    author = models.ForeignKey(get_user_model(),
                               verbose_name='Автор',
                               on_delete=CASCADE,
                               related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.text[:20]


class Tag(models.Model):
    name = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# class ArticleTag(models.Model):
#     article = models.ForeignKey('api.Article', on_delete=models.CASCADE)
#     tag = models.ForeignKey('api.Tag', on_delete=models.CASCADE)
#
#     def __str__(self):
#         return f'{self.article} - {self.tag}'




