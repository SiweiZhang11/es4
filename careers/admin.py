from django.contrib import admin

from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'team', 'location', 'contract', 'is_open']
    list_editable = ['is_open']
    list_filter = ['is_open', 'team', 'contract']
    search_fields = ['title', 'summary']
    prepopulated_fields = {'slug': ['title']}
