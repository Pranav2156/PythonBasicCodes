from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView,
)
from .models import Book

class BookListView(ListView):
    model = Book
    template_name = "book_list.html"
    context_object_name = "books"

class BookCreateView(CreateView):
    model = Book
    fields = [
        'name',
        'author',
        'publisher',
        'year',
    ] 
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

class BookUpdateView(UpdateView):
    model = Book
    fields = [
        'name',
        'author',
        'publisher',
        'year',
    ]
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')

class BookDeleteView(DeleteView):
    model = Book
    template_name = 'book_form.html'
    success_url = reverse_lazy('book_list')
