from rest_framework import serializers
from api.models import Article, Comment, Tag


class ArticleListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ['id', 'title', 'created_at', 'updated_at']

class ArticleCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ['title', 'text', 'author']

    def validate_title(self, value):
        if len(value) < 3:
            raise (serializers.ValidationError
                      ('Title should be at least 3 characters long'))
        return value

    def validate_text(self, value):
        if 'fuck' in value:
            raise serializers.ValidationError('Don\'t use the F word')
        return value

    def validate (self, data):
        text = data.get('text')
        title = data.get('title')
        author = data.get('author')

        if text == title:
            raise (serializers.ValidationError
                    ('Text should not be the same as title'))

        if author.lower() in ['ildar', 'sultan', 'mark', 'bob marley']:
            raise (serializers.ValidationError
                    (f'We don\'t like author {author}'))
        return data

class CommentNestedSerializer (serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['text', 'author']

class TagNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'created_at']
        read_only_fields = fields



class ArticleDetailSerializer(serializers.ModelSerializer):
    comments = CommentNestedSerializer(many=True, read_only=True)
    # tags = TagNestedSerializer(many=True, read_only=True)
    tags = serializers.SerializerMethodField(method_name='get_tags')

    class Meta:
        model = Article
        fields = ['id', 'text', 'author', 'created_at', 'updated_at', 'comments', 'tags']


    def get_tags(self, article, *args, **kwargs):
        return article.tags.values_list('name', flat=True)


class ArticlePostSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=100)
    text = serializers.CharField(max_length=2000)
    author = serializers.CharField(max_length=50)

class ArticleGetSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=100)
    text = serializers.CharField(max_length=2000)
    author = serializers.CharField(max_length=50)

    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()