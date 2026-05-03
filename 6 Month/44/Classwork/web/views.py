from django.shortcuts import render
from web.models import Article

# Create your views here.
def show_index(request):
    print(request.GET)
    print(request.GET.get('id'))
    print(request.GET.getlist('id'))
    return render(request, 'index.html')

def article_create(request):
    if request.method == "GET":
        return render(request, 'article_create.html')

    elif request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        text = request.POST.get('text')

        context = {
            'title': title,
            'content': text,
            'author': author,
        }

        Article.objects.get(title='title', text='text', author='author')

        return render(request, 'article_view.html', context)
