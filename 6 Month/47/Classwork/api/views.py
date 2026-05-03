from datetime import datetime
import json
from http.client import responses

from django.http import HttpResponse, JsonResponse, HttpResponseNotAllowed
from django.shortcuts import render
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