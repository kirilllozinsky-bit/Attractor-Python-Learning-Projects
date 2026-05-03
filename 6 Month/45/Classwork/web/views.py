from django.shortcuts import render, redirect, get_object_or_404
from web.models import Article
from django.http import HttpResponseRedirect

# Create your views here.
def show_index(request):
    articles = Article.objects.all()
    return render(request, 'index.html', {'articles': articles})

def article_create(request):
    if request.method == "GET":
        return render(request, 'article_create.html')

    elif request.method == "POST":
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

def article_detail_view (request, id):
    article = get_object_or_404(Article, id=id)
    # article = Article.objects.get(id=id)
    return render(request, 'article_detail.html', {'article': article})
