from django.shortcuts import render, redirect
from django.http import HttpResponse
from .utils import scrape_kitapyurdu 
from .models import ScrapedBook 
from django.db.models import Count
import openpyxl
from openpyxl.worksheet.table import Table, TableStyleInfo


def home_view(request):
    """
    Renders search dashboard and triggers web scraper upon submission.
    """
    if request.method == "POST":
        searched_term = request.POST.get("author_name")
        if searched_term:
            scrape_kitapyurdu(searched_term)
            return redirect('search_detail', query=searched_term)
            
    return render(request, "scraper/index.html")


def results_view(request):
    """
    Lists unique search queries along with total scraped book metrics.
    """
    searches = ScrapedBook.objects.values('search_query').annotate(total_books=Count('id')).order_by('-search_query')
    return render(request, "scraper/results.html", {"searches": searches})


def search_detail_view(request, query):
    """
    Displays dataset entries associated with a specific search query.
    """
    books = ScrapedBook.objects.filter(search_query=query).order_by('rank_number')
    context = {
        "query": query,
        "books": books
    }
    return render(request, "scraper/detail.html", context)


def export_excel_view(request, query):
    """
    Generates a stylized Excel report (.xlsx) using openpyxl for export.
    """
    books = ScrapedBook.objects.filter(search_query=query).order_by('rank_number')

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Book List"

    # Append Header & Rows
    ws.append(["Index", "Search Query", "Book Title", "Price"])
    for book in books:
        ws.append([book.rank_number, book.search_query, book.book_title, book.price])

    # Format Excel Table Range
    total_rows = len(books) + 1  
    table_range = f"A1:D{total_rows}"

    table = Table(displayName="BookTable", ref=table_range)
    style = TableStyleInfo(
        name="TableStyleMedium9",
        showFirstColumn=False,
        showLastColumn=False,
        showRowStripes=True,
        showColumnStripes=False
    )
    table.tableStyleInfo = style
    ws.add_table(table)

    # Set Column Widths
    ws.column_dimensions['A'].width = 10
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 45
    ws.column_dimensions['D'].width = 15

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    file_name = f"{query.replace(' ', '_')}_Books.xlsx"
    response["Content-Disposition"] = f'attachment; filename="{file_name}"'

    wb.save(response)
    return response