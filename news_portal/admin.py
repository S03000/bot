from django.contrib import admin
from .models import (
    Advertisement,
    Article,
    ArticleVersion,
    Category,
    Comment,
    Newsletter,
    Rating,
    Tag,
    User,
)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_staff')
    search_fields = ('username', 'email')
    list_filter = ('role', 'is_staff')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color_scheme')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'popularity')
    prepopulated_fields = {'slug': ('name',)}


class ArticleVersionInline(admin.TabularInline):
    model = ArticleVersion
    extra = 0


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'author', 'published_at', 'views', 'is_featured')
    list_filter = ('status', 'is_breaking', 'is_featured', 'is_editor_choice', 'category')
    search_fields = ('title', 'summary', 'content')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ArticleVersionInline]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'article', 'created_at', 'moderation_status')
    list_filter = ('moderation_status',)


admin.site.register(Rating)
admin.site.register(Newsletter)
admin.site.register(Advertisement)
