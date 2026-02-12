from rest_framework import serializers
from .models import Article, Category, Comment, Rating, Tag, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'avatar', 'bio', 'website', 'twitter', 'linkedin', 'role')


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'author', 'article', 'text', 'created_at', 'likes', 'parent', 'moderation_status')
        read_only_fields = ('moderation_status',)


class ArticleSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(read_only=True, many=True)
    average_rating = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = '__all__'

    def get_average_rating(self, obj):
        values = list(obj.ratings.values_list('score', flat=True))
        return round(sum(values) / len(values), 2) if values else None


class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ('id', 'user', 'article', 'score')
        read_only_fields = ('user',)
