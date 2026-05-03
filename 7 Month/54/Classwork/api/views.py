from django.core.serializers import get_serializer
from django.db.models.fields import return_None
from rest_framework.views import APIView
from rest_framework.response import Response
from api.models import Article
from rest_framework import status
from rest_framework.generics import get_object_or_404
from api import serializers
class ArticleListCreateView(APIView):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()
        serializer = serializers.ArticleListSerializer(articles, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = serializers.ArticleCreateSerializer(data=request.data)

        # serializer.is_valid(raise_exception=True)
        # article= Article.objects.create(**serializer.validated_data)
        #
        # serializer = serializers.ArticleGetSerializer(article)
        if serializer.is_valid():
            article = serializer.save()
            print(article)
            get_serializer = serializers.ArticleGetSerializer(instance=article)
            return Response(get_serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ArticleReadUpdateDeleteView(APIView):
    def dispatch(self, request, *args, **kwargs):
       self.article = get_object_or_404(Article, id=kwargs.get('id'))
       return super().dispatch(request, *args, **kwargs)

    def get_response_data(self):
        serializer = serializers.ArticleDetailSerializer(instance=self.article)
        return serializer.data

    def get(self, request, id, *args, **kwargs):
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


