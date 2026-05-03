from rest_framework.pagination import PageNumberPagination
from api.models import Article, Comment
from api import serializers
from rest_framework import generics
from rest_framework import permissions

class MyPaginator(PageNumberPagination):
    page_size = 3

class ArticleListCreateView(generics.ListCreateAPIView):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleCreateSerializer
    pagination_class = MyPaginator
    permission_classes = (permissions.IsAuthenticated, )

class ArticleReadUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
    lookup_url_kwarg = 'id'

class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
