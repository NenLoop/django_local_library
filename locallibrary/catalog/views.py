from django.shortcuts import render
from .models import Author, Book, BookInstance, Genre

# Create your views here.

def index(request):
    num_books = Book.objects.all().count()
    num_instances = BookInstance.objects.all().count()

    num_instances_available = BookInstance.objects.filter(status__exact='a').count()
    num_authors = Author.objects.count()

    num_genre = Genre.objects.count()
    num_title_with_word_habit = Book.objects.filter(title__icontains='habit').count()

    context = {
        'num_books': num_books,
        'num_instances': num_instances,
        'num_instances_available': num_instances_available,
        'num_authors': num_authors,
        'num_genre': num_genre,
        'num_title_with_word_habit': num_title_with_word_habit

    }

    return render(request, 'index.html', context=context)
