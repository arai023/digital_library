from django.db import models

#This is a database table.
#Citation: https://www.geeksforgeeks.org/python/e-book-library-using-django/

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title}"
