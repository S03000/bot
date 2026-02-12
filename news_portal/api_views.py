from django.db.models import F, Q
from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Article, Category, Comment, Rating, Tag
from .serializers import (
    ArticleSerializer,
    CategorySerializer,
    CommentSerializer,
    RatingSerializer,
    TagSerializer,
)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all().order_by('-popularity')
    serializer_class = TagSerializer


class ArticleViewSet(viewsets.ModelViewSet):
    lookup_field = 'slug'
    queryset = Article.objects.select_related('author', 'category').prefetch_related('tags').all()
    serializer_class = ArticleSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields = ('category__slug', 'status', 'is_featured', 'is_breaking', 'is_editor_choice')
    search_fields = ('title', 'summary', 'content', 'tags__name')
    ordering_fields = ('published_at', 'views', 'likes', 'updated_at')

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.query_params.get('q')
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query)
                | Q(summary__icontains=query)
                | Q(content__icontains=query)
                | Q(tags__name__icontains=query)
            ).distinct()
        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        article = self.get_object()
        article.likes = F('likes') + 1
        article.save(update_fields=['likes'])
        article.refresh_from_db()
        return Response({'likes': article.likes})

    @action(detail=True, methods=['post'])
    def dislike(self, request, pk=None):
        article = self.get_object()
        article.dislikes = F('dislikes') + 1
        article.save(update_fields=['dislikes'])
        article.refresh_from_db()
        return Response({'dislikes': article.dislikes})


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.select_related('author', 'article').all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
