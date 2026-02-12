from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .api_views import ArticleViewSet, CategoryViewSet, CommentViewSet, RatingViewSet, TagViewSet

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('tags', TagViewSet)
router.register('articles', ArticleViewSet)
router.register('comments', CommentViewSet)
router.register('ratings', RatingViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
