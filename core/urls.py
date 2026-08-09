from django.contrib import admin
from django.urls import path
from scraper.views import home_view, results_view, search_detail_view, export_excel_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('results/', results_view, name='results'),
    path('results/<str:query>/', search_detail_view, name='search_detail'),
    path('export-excel/<str:query>/', export_excel_view, name='export_excel'),
]