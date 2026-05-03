from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework import generics, permissions, viewsets, filters, mixins, status

from api.models import Article, Comment, Tag
from api import serializers
from rest_framework.decorators import action

class MyPaginator(PageNumberPagination):
    page_size = 3

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleListSerializer
    pagination_class = MyPaginator
    lookup_url_kwarg = 'id'

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title']
    ordering = ['-created_at', 'created_at', 'title' ]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Article.objects.all()
        return Article.objects.filter(author=self.request.user)

    def perform_destroy(self, instance):
        instance.status = 'Deleted'
        instance.save()

    def get_serializer_class(self):
        if self.request.method in ('PATCH', 'PUT', 'POST'):
            return serializers.ArticleCreateSerializer

        if self.action == 'retrieve':
            return serializers.ArticleDetailSerializer

        return self.serializer_class

    @action(detail=True, methods=['get'])
    def comments(self, request, id):
        comments = Article.objects.get(id=id).comments.all()
        comments_serializer = serializers.CommentBaseSerializer(comments, many=True)

        return Response(comments_serializer.data)

    @action(detail=False, methods=['get'])
    def all_comments(self, request):
        comments = Article.objects.all()
        comments_serializer = serializers.CommentBaseSerializer(comments, many=True)

        return Response(comments_serializer.data)





# class ArticleViewSet(viewsets.ReadOnlyModelViewSet):
#     queryset = Article.objects.all()
#     serializer_class = serializers.ArticleListSerializer
#
#     def get_serializer_class(self):
#         if self.action == 'retrieve':
#             return serializers.ArticleDetailSerializer
#         return self.serializer_class



# class ArticleViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):
#     queryset = Article.objects.all()
#     serializer_class = serializers.ArticleListSerializer
#
#     def get_serializer_class(self):
#         if self.request.method in ('POST'):
#             return serializers.ArticleCreateSerializer
#         return self.serializer_class



# class ArticleViewSet(viewsets.ViewSet):
#     queryset = Article.objects.all()
#
#     def list(self, request, *args, **kwargs):
#         serializer = serializers.ArticleListSerializer(self.queryset, many=True)
#         return Response(serializer.data)
#
#     def retrieve(self, request, pk=None, *args, **kwargs):
#         article = Article.objects.get(pk=pk)
#         serializer = serializers.ArticleDetailSerializer(article)
#         return Response(serializer.data)
#
#     def create(self, request, *args, **kwargs):
#         serializer = serializers.ArticleCreateSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#         return Response(serializer.data)
#
#     def partial_update (self, request, pk=None, *args, **kwargs):
#         article = Article.objects.get(pk=pk)
#         serializer = serializers.ArticleCreateSerializer(article, data=request.data, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#
#         return Response(serializer.data)
#
#     def destroy(self, request, pk=None, *args, **kwargs):
#         article = Article.objects.get(pk=pk)
#         article.delete()
#
#         return Response(status=status.HTTP_204_NO_CONTENT)

#
class ArticleReadUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
    lookup_url_kwarg = 'id'
    # permission_classes = [permissions.DjangoModelPermissions]

class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
