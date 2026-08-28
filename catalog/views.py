import random
from django.shortcuts import render
from .models import Book


def home(request):
    featured_books = Book.objects.all()[:6]

    all_books = list(Book.objects.all())
    book_of_the_day = random.choice(all_books) if all_books else None

    context = {
        'featured_books': featured_books,
        'book_of_the_day': book_of_the_day,
    }
    return render(request, 'catalog/home.html', context)
