from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('article/<slug:slug>/', views.article_detail, name='article_detail'),
    path('article/<slug:slug>/save/', views.save_article, name='save_article'),
    path('article/<slug:slug>/comment/', views.post_comment, name='post_comment'),
    path('search/', views.search, name='search'),
    path('profile/', views.profile, name='profile'),
    path('newsletter/subscribe/', views.newsletter_subscribe, name='newsletter_subscribe'),
]
