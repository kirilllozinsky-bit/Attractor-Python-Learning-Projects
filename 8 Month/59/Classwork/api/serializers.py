from rest_framework import serializers
from setuptools.package_index import user_agent

from accounts.models import User
from api.models import Article, Comment, Tag
from accounts.serializers import UserNestedSerializer


# class ArticleListSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Article
#         fields = ['id', 'title', 'author', 'created_at', 'updated_at']
#
#
# class ArticleCreateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Article
#         fields = ['title', 'text', 'author']
#
#     def validate_title(self, value):
#         if len(value) < 3:
#             raise serializers.ValidationError('Title should be at least 3 characters long')
#
#         return value
#
#     def validate_text(self, value):
#         if 'fuck' in value:
#             raise serializers.ValidationError('Inappropriate word in text')
#
#         return value
#
#     def validate(self, data):
#         text = data.get('text')
#         title = data.get('title')
#         author = data.get('author')
#
#         if text == title:
#             raise serializers.ValidationError('Text should not be the same as title')
#
#         if author.lower() in ['ildar', 'sultan', 'mark', 'bob marley']:
#             raise serializers.ValidationError(f'We dont like {author}')
#
#         return data
#
#
# class CommentNestedSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Comment
#         fields = ['text', 'author']
#
# class ArticleDetailSerializer(serializers.ModelSerializer):
#     comments = CommentNestedSerializer(many=True, read_only=True)
#     # tags = TagNestedSerializer(many=True, read_only=True)
#     tags = serializers.SerializerMethodField(method_name='get_tags', read_only=True)
#
#     class Meta:
#         model = Article
#         fields = ['id', 'text', 'author', 'created_at', 'updated_at', 'comments', 'tags']
#
#     def get_tags(self, article, *args, **kwargs):
#         return article.tags.values_list('name', flat=True)
#
#
# class ArticlePostSerializer(serializers.Serializer):
#     title = serializers.CharField(max_length=100)
#     text = serializers.CharField(max_length=2000)
#     author = serializers.CharField(max_length=50)
#
#
# class ArticleGetSerializer(serializers.Serializer):
#     id = serializers.IntegerField()
#     title = serializers.CharField(max_length=100)
#     text = serializers.CharField(max_length=2000)
#     author = serializers.CharField(max_length=50)
#
#     created_at = serializers.DateTimeField()
#     updated_at = serializers.DateTimeField()
#
#
# class ArticlePatchSerializer(serializers.Serializer):
#     title = serializers.CharField(max_length=100, required=False)
#     text = serializers.CharField(max_length=2000, required=False)
#     author = serializers.CharField(max_length=50, required=False)
#
#
# class ArticleCreateSerializerTwo(serializers.ModelSerializer):
#     tags = serializers.PrimaryKeyRelatedField(
#         queryset=Tag.objects.all(),
#         many=True,
#     )
#
#     class Meta:
#         model = Article
#         fields = ['title', 'text', 'author', 'tags']
#
#     def create(self, validated_data):
#         tags = validated_data.pop('tags')
#         article = Article.objects.create(**validated_data)
#         article.tags.set(tags)
#
#         return article



class ArticleBaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ('id', 'title', 'text', 'author', 'status', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')


class CommentNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ('id', 'author', 'text', 'created_at', 'updated_at', 'article')
        read_only_fields = ('id', 'created_at', 'updated_at')


class ArticleListSerializer(ArticleBaseSerializer):
    tags = serializers.SerializerMethodField(method_name='get_tags')
    author = UserNestedSerializer(read_only=True)

    class Meta:
        model = Article
        fields = ArticleBaseSerializer.Meta.fields + ('tags', 'author')


    def get_tags(self, article, *args, **kwargs):
        return article.tags.values_list('name', flat=True)


class ArticleDetailSerializer(ArticleBaseSerializer):
    tags = serializers.SerializerMethodField(method_name='get_tags')
    comments =CommentNestedSerializer(many=True, read_only=True)

    class Meta(ArticleBaseSerializer.Meta):
        fields = ArticleBaseSerializer.Meta.fields + ('comments', 'tags')

    def get_tags(self, article, *args, **kwargs):
        return article.tags.values_list('name', flat=True)


class ArticleCreateSerializer(ArticleBaseSerializer):
    tags_names = serializers.ListField(required=False)
    author_id = serializers.IntegerField(required=False)

    class Meta(ArticleBaseSerializer.Meta):
        fields = ArticleBaseSerializer.Meta.fields + ('tags_names', 'author_id')

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError('Title should be at least 3 characters long')

        return value

    def validate_text(self, value):
        if 'fuck' in value:
            raise serializers.ValidationError('Inappropriate word in text')

        return value

    def validate(self, data):
        text = data.get('text')
        title = data.get('title')
        author = data.get('author_id')

        if text == title:
            raise serializers.ValidationError('Text should not be the same as title')

        user = User.objects.get(id=author)

        if user.username.lower() in ['ildar', 'sultan', 'mark', 'bob marley']:
            raise serializers.ValidationError(f'We dont like {author}')

        return data

