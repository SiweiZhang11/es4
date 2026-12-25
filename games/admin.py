from django.contrib import admin

from .models import Game, Platform


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'release_date', 'order', 'is_featured', 'is_published']
    list_editable = ['order', 'is_featured', 'is_published']
    list_filter = ['status', 'is_published', 'platforms']
    search_fields = ['title', 'tagline']
    prepopulated_fields = {'slug': ['title']}
    filter_horizontal = ['platforms']
    fieldsets = [
        (None, {'fields': ['title', 'slug', 'tagline', 'description']}),
        ('Details', {'fields': ['genre', 'players', 'platforms', 'status', 'release_date']}),
        ('Look', {'fields': ['colour', 'illustration', 'cover']}),
        ('Links', {'fields': ['trailer_url', 'store_url']}),
        ('Visibility', {'fields': ['is_published', 'is_featured', 'order']}),
    ]


admin.site.register(Platform)
