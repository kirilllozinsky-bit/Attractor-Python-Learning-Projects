from django.template.base import filter_raw_string
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

from api.models import Article, Comment, Tag
from api import serializers
from rest_framework import generics, permissions, viewsets, filters
from rest_framework.decorators import action

class MyPaginator(PageNumberPagination):
    page_size = 3

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.filter(title='BOGDAN')
    serializer_class = serializers.ArticleCreateSerializer
    pagination_class = MyPaginator
    lookup_url_kwarg = 'id'

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title']
    ordering_fields = ['-created_at']
    filterset_fields = ['title', 'author', 'text']

    def get_queryset(self):
        if self.request.user.is_staff:
            return Article.objects.create()

        return Article.objects.filter(author=self.request.user)

    def perform_destroy(self, instance):
        instance.status = 'Deleted'
        instance.save()

    def get_serializer_class(self):
        if self.request.method in ('PATCH', 'PUT', 'POST'):
            return serializers.ArticleCreateSerializer

        if self.action == 'retrieve':
            return serializers.ArticleCreateSerializer

        return self.serializer_class

    @action(detail=True, methods=['get'])
    def comments(self, request, id):
        comments = Article.objects.get(id=id).comments.all()
        comment_serializer = serializers.CommentNestedSerializer(comments, many=True)

        return Response(comment_serializer.data)

    @action(detail=True, methods=['get'])
    def all_comments(self, request):
        comments = Article.objects.all()
        comment_serializer = serializers.CommentNestedSerializer(comments, many=True)

        return Response(comment_serializer.data)




#     def perform_create(self, serializer: serializers.ArticleCreateSerializer):
#         data = dict(serializer.validated_data)
#         print(data)
#         tags = data.pop('tags_names')
#         print(type(tags))
#
#         article = Article.objects.create(**data)
#         self.link_tags(article, tags)
#
#     def link_tags(self, create_tags,  article: Article, tags: list[str]):
#         existing_tags = Tag.objects.filter(name__in=tags)
#         existing_tags_names = existing_tags.values_list('name', flat=True)
#
#         none_existing_tags_names = set(tags) - set(existing_tags_names)
#
#         if none_existing_tags_names:
#             created_tags = self.create_tags(none_existing_tags_names)
#             existing_tags = (*existing_tags, *created_tags)
#
#         article.tags.add(*existing_tags)
#
#     def create_tags(self, none_existing_tags: set[str]):
#         return Tag.objects.bulk_create((
#             Tag(name=n) for n in none_existing_tags
#         ))
#
# class ArticleReadUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Article.objects.all()
#     serializer_class = serializers.ArticleDetailSerializer
#     lookup_url_kwarg = 'id'
#     permission_classes = [permissions.DjangoModelPermissions]
#
# class CommentListCreateView(generics.ListCreateAPIView):
#     queryset = Comment.objects.all()
#     serializer_class = serializers.ArticleDetailSerializer
