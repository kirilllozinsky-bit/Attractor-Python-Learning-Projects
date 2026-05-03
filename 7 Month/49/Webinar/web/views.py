from django.shortcuts import render, redirect, get_object_or_404
from setuptools.config.pyprojecttoml import validate

from web.models import Article
from web.forms import ArticleForm
from django.http import HttpResponseRedirect

# Create your views here.
def show_index(request):
    articles = Article.objects.all()
    return render(request, 'index.html', {'articles': articles})

def article_create(request):
    if request.method == "GET":
        # context = {
        #     'ststus choices': Article.StatusChoices.choices,
        #     'numers': ['2', '4', '6', '8', '10']
        # }
        return render(request, 'article_create.html', {'form': ArticleForm})

    elif request.method == "POST":
        form = ArticleForm(data=request.POST)

        print(form.errors)

        if form.is_valid():

            title = request.POST.get('title')
            author = request.POST.get('author')
            text = request.POST.get('text')

            article = Article.objects.create(
                title=title,
                author=author,
                text=text)

            # context = {
            #     'title': title,
            #     'content': text,
            #     'author': author,
            # }

            # Article.objects.get(title='title', text='text', author='author')

            # return HttpResponseRedirect(f'/articles/{article.id}')
            return redirect('article_detail', id=article.id)
        else:
            return render(request, 'article_create.html', {'form': form})




def article_detail_view (request, id):
    article = get_object_or_404(Article, id=id)
    # article = Article.objects.get(id=id)
    return render(request, 'article_detail.html', {'article': article})
