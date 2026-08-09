from django.db import models

class ScrapedBook(models.Model):
    """
    Model architecture representing scraped books from Kitapyurdu,
    stored in the relational SQL database.
    """
    search_query = models.CharField(max_length=100) # Search query executed by the bot
    rank_number = models.IntegerField()             # Position index of the book on the page
    book_title = models.CharField(max_length=255)    # Book title
    price = models.CharField(max_length=50)         # Book price
    created_at = models.DateTimeField(auto_now_add=True) # Timestamp of database insertion

    def __str__(self):
        return f"{self.book_title} - {self.price}"