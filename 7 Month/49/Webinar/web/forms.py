from django import forms
from django.forms import widgets

from web import models
# class ArticleForm(forms.Form):
#     title = forms.CharField(max_length=100, required=True, label='title')
#     author = forms.CharField(max_length=100, required=True, label='Author')
#     status = forms.ChoiceField(choices=models.Article.StatusChoices.choices, required=True)
#     text = forms.CharField(max_length=1000, required=True, label='Text', widget=forms.Textarea(
#         attrs={'class': 'form-control mb-3'}
#     ))
#

class ArticleForm(forms.ModelForm):
    class Meta:
        model = models.Article
        # fields = '__all__'
        fields = ['title', 'author', 'text', 'status']

        widgets = {
            'title': widgets.TextInput(attrs={
                'class': 'form-control mb-3'
                'placeholder : Best title goes here'
            }),
            'author': widgets.TextInput(attrs={
                'class': 'form-control mb-3'
                'placeholder : Best author ever'
            }),
            'status': widgets.Select(attrs={
                'class': 'form-control mb-3'
            }),
            'TEXT': widgets.Textarea(attrs={
                'class': 'form-control mb-3'
            }),
        }

        def clean_title(self):
            title = self.cleaned_data.get('title')

            if len(title) < 5:
                raise forms.ValidationError('Title must be '
                                            'at least 5 characters long')
            if 'kek' in title:
                raise forms.ValidationError('Title must not contain kek')

            return title



