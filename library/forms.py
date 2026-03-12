from django import forms
from .models import Book

#Creates a HTML form

#Citation: https://www.geeksforgeeks.org/python/e-book-library-using-django/

class AddBook(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'note']