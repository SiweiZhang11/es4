from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'game', 'published_at', 'is_published']
    list_filter = ['is_published', 'game']
    search_fields = ['title', 'summary', 'body']
    prepopulated_fields = {'slug': ['title']}
    date_hierarchy = 'published_at'
