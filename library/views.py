from django.shortcuts import render, redirect
from .models import Book
from .forms import AddBook
from django.db.models import Q


def booklist(request):
    
    if request.method == 'POST':
        form = AddBook(request.POST)
        if form.is_valid():
            form.save()
            print("Book saved successfully")
            return redirect('booklist')
    else:
        form = AddBook()

    searchtext = request.GET.get('q', '')

    if searchtext:
        books = Book.objects.filter(
            Q(title__icontains=searchtext) |
            Q(author__icontains=searchtext) |
            Q(note__icontains=searchtext)
        )
    else:
        books = Book.objects.all()

    return render(request, 'library/booklist.html', {'books': books, 'form': form, 'searchtext': searchtext})
