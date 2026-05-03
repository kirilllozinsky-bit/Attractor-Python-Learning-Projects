from rest_framework import serializers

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