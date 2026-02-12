from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CommentForm, NewsletterForm
from .models import Article, Category, Comment, ViewHistory


def home(request):
    featured = Article.objects.filter(status='published', is_featured=True).select_related('author', 'category')[:5]
    editor_choice = Article.objects.filter(status='published', is_editor_choice=True)[:4]
    popular = Article.objects.filter(status='published').order_by('-views')[:6]
    latest = Article.objects.filter(status='published').select_related('author', 'category')
    categories = Category.objects.annotate(article_count=Count('articles'))
    paginator = Paginator(latest, 9)
    page_obj = paginator.get_page(request.GET.get('page', 1))
    return render(request, 'news/home.html', {
        'featured': featured,
        'editor_choice': editor_choice,
        'popular': popular,
        'categories': categories,
        'page_obj': page_obj,
        'newsletter_form': NewsletterForm(),
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    articles = Article.objects.filter(status='published', category=category).order_by('-published_at')
    return render(request, 'news/category.html', {'category': category, 'articles': articles})


def article_detail(request, slug):
    article = get_object_or_404(Article.objects.select_related('author', 'category'), slug=slug, status='published')
    related = Article.objects.filter(category=article.category, status='published').exclude(pk=article.pk)[:3]
    comments = Comment.objects.filter(article=article, moderation_status='approved', parent__isnull=True).select_related('author')
    form = CommentForm()

    article.views += 1
    article.save(update_fields=['views'])

    if request.user.is_authenticated:
        ViewHistory.objects.create(user=request.user, article=article)

    return render(request, 'news/article.html', {
        'article': article,
        'related': related,
        'comments': comments,
        'comment_form': form,
    })


@login_required
def profile(request):
    history = request.user.view_history.select_related('article')[:20]
    saved = request.user.saved_articles.filter(status='published')
    return render(request, 'news/profile.html', {'history': history, 'saved': saved})


def search(request):
    query = request.GET.get('q', '')
    articles = Article.objects.filter(status='published')
    if query:
        articles = articles.filter(
            Q(title__icontains=query)
            | Q(summary__icontains=query)
            | Q(content__icontains=query)
            | Q(tags__name__icontains=query)
            | Q(category__name__icontains=query)
        ).distinct()
    return render(request, 'news/search.html', {'articles': articles, 'query': query})


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({'ok': True})
    return JsonResponse({'ok': False, 'errors': form.errors}, status=400)


@login_required
@require_POST
def save_article(request, slug):
    article = get_object_or_404(Article, slug=slug, status='published')
    request.user.saved_articles.add(article)
    return JsonResponse({'ok': True})


@login_required
@require_POST
def post_comment(request, slug):
    article = get_object_or_404(Article, slug=slug, status='published')
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.author = request.user
        comment.article = article
        comment.moderation_status = 'pending'
        comment.save()
    return redirect('article_detail', slug=slug)
