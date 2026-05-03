from datetime import datetime
import json
from email.quoprimime import body_check
from http.client import responses

from django.http import HttpResponse, JsonResponse, HttpResponseNotAllowed, HttpResponseNotFound
from django.shortcuts import render, get_object_or_404
from django.template.context_processors import request
from django.views.decorators.csrf import ensure_csrf_cookie

from web.models import Article


# def echo_view(request, *args, **kwargs):
#     answer = {
#         'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
#         'method': request.method,
#     }
#
#     answer_as_json = json.dumps(answer)
#     response = HttpResponse(answer_as_json)
#     response['Content-Type'] = 'application/json'
#     return response

    # articles = Article.objects.all()

def echo_view(request, *args, **kwargs):
    if request.headers.get('SECRET_HEADER_TIME') != 'asdasdasdasd':
        return HttpResponse(status=401)
    print(request.headers)
    answer =  {
        'time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'method': request.method,
    }

    print(request.body)
    if request.body:
        answer['content'] = json.loads(request.body)

    return JsonResponse(answer)

@ensure_csrf_cookie
def get_token_view(request, *args, **kwargs):
    if request.method == 'GET':
        return HttpResponse
    else:
        return HttpResponseNotAllowed('Only GET is allowed')


def article_list_view(request, *args, **kwargs):
    if request.method == 'GET':
        articles = list(Article.objects.values())
        return JsonResponse(articles, safe=False)

    elif request.method == 'POST':
        body = json.loads(request.body)
        article = Article.objects.create(**body)

        article.save()

        response = {
            'id': article.id,
            'title': article.title,
            'text': article.text,
            'author': article.author,
            'created_at': article.created_at,
            'updated_at': article.updated_at,
        }
        return JsonResponse(response)


def article_update_review(request, id, *args, **kwargs):
    article = get_object_or_404(Article, id=id)
    if not article:
        return HttpResponseNotFound(f'Article withd {id} id, not found')

    if request.method == 'DELETE':
        article.delete()

        return JsonResponse(status=204,
                        data={
        'success': True,
    })

    if request.method == 'GET':
        response = {
            'id': article.id,
            'title': article.title,
            'text': article.text,
            'author': article.author,
            'created_at': article.created_at,
            'updated_at': article.updated_at,
        }
        return JsonResponse(response)


    body = json.loads(request.body)

    for key, value in body.items():
        setattr(article, key, value)

    article.save()

    response = {
        'id': article.id,
        'title': article.title,
        'text': article.text,
        'author': article.author,
        'created_at': article.created_at,
        'updated_at': article.updated_at,

    }
    return JsonResponse(response)


