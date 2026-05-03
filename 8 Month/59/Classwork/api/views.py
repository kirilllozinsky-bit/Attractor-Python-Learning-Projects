from rest_framework.pagination import PageNumberPagination
from api.models import Article, Comment, Tag
from api import serializers
from rest_framework import generics, permissions

class MyPaginator(PageNumberPagination):
    page_size = 3

class ArticleListCreateView(generics.ListCreateAPIView):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleCreateSerializer
    pagination_class = MyPaginator
    # permission_classes = (permissions.IsAuthenticated, )
    permission_classes = [permissions.DjangoModelPermissions]
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return serializers.ArticleCreateSerializer

        return self.serializer_class

    def perform_create(self, serializer: serializers.ArticleCreateSerializer):
        data = dict(serializer.validated_data)
        print(data)
        tags = data.pop('tags_names')
        print(type(tags))

        article = Article.objects.create(**data)
        self.link_tags(article, tags)

    def link_tags(self, create_tags,  article: Article, tags: list[str]):
        existing_tags = Tag.objects.filter(name__in=tags)
        existing_tags_names = existing_tags.values_list('name', flat=True)

        none_existing_tags_names = set(tags) - set(existing_tags_names)

        if none_existing_tags_names:
            created_tags = self.create_tags(none_existing_tags_names)
            existing_tags = (*existing_tags, *created_tags)

        article.tags.add(*existing_tags)

    def create_tags(self, none_existing_tags: set[str]):
        return Tag.objects.bulk_create((
            Tag(name=n) for n in none_existing_tags
        ))

class ArticleReadUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Article.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
    lookup_url_kwarg = 'id'
    permission_classes = [permissions.DjangoModelPermissions]

class CommentListCreateView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = serializers.ArticleDetailSerializer
