from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Article, Category


class NewsPortalTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='author', email='a@a.com', password='pass1234')
        self.category = Category.objects.create(name='Tech', slug='tech')
        self.article = Article.objects.create(
            title='Test News',
            slug='test-news',
            summary='Short summary',
            content='word ' * 500,
            author=self.user,
            category=self.category,
            status='published',
        )

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_article_reading_time(self):
        self.assertGreaterEqual(self.article.reading_time_minutes, 2)
