from django.contrib import admin
from .models import ScrapedBook

@admin.register(ScrapedBook)
class ScrapedBookAdmin(admin.ModelAdmin):
    list_display = ('search_query', 'rank_number', 'book_title', 'price', 'created_at')
    list_filter = ('search_query', 'created_at')
    search_fields = ('book_title', 'search_query')