from django.db.models.fields import return_None
from rest_framework.views import APIView
from rest_framework.response import Response
from api.models import Article
from rest_framework import status
from rest_framework.generics import get_object_or_404
from api import serializers
class ArticleListCreateView(APIView):
    def get(self, request, *args, **kwargs):
        # print(f'THIS IS ARTICLE THROUGH all(){Article.objects.all()}')
        # print(f'THIS IS ARTICLE THROUGH values(){Article.objects.values()}')
        articles = Article.objects.values()
        serializer = serializers.ArticleGetSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = serializers.ArticlePostSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        article= Article.objects.create(**serializer.validated_data)

        serializer = serializers.ArticleGetSerializer(article)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
        # title = request.data.get('title')
        # text = request.data.get('text')
        # author = request.data.get('author')
        # type = request.data.get('type')
        # # if type(text) != float:
        # #     return Response(
        # #         {'error', 'Fill all fields'},
        # #         status=status.HTTP_400_BAD_REQUEST
        # #
        # #     )
        #
        # if not all((title, text, author, type)):
        #     return Response(
        #         {'error', 'all fields are rquired'},
        #         status=status.HTTP_400_BAD_REQUEST
        #     )
        #
        # article = Article.objects.create(**request.data)
        #
        # return Response({
        #     'id': article.id,
        #     'title': article.title,
        #     'text': article.text,
        #     'type': article.type,
        #     'author': article.author,
        #     'created_at': article.created_at,
        #     'updated_at': article.updated_at,
        # })

class ArticleReadUpdateDeleteView(APIView):
    def dispatch(self, request, *args, **kwargs):
       self.article = get_object_or_404(Article, id=kwargs.get('id'))

       return super().dispatch(request, *args, **kwargs)

    def get_response_data(self):
        serializer = serializers.ArticleGetSerializer(instance=self.article)
        return Response(serializer.data)

        # return {
        #     'id': self.article.id,
        #     'title': self.article.title,
        #     'text': self.article.text,
        #     'type': self.article.type,
        #     'author': self.article.author,
        #     'created_at': self.article.created_at,
        #     'updated_at': self.article.updated_at,
        # }

    def get(self, request, id, *args, **kwargs):
        # article = get_object_or_404(Article, id=id)
        # article_dto = {
        #     'id': article.id,
        #     'title': article.title,
        #     'text': article.text,
        #     'type': article.type,
        #     'author': article.author,
        #     'created_at': article.created_at,
        #     'updated_at': article.updated_at,
        # }

        return Response(self.get_response_data())

    def patch(self, request, *args, **kwargs):
        serializer = serializers.ArticlePostSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        for key, value in serializer.validated_data.items():
            setattr(self.article, key, value)
        self.article.save()

        return self.get_response_data()
    def delete(self, request, *args, **kwargs):
        self.article.delete()

        return Response()


