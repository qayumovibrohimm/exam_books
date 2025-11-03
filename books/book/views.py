from django.shortcuts import render
from .models import Book
from django.urls import reverse_lazy
from django.views.generic import ListView, DeleteView, TemplateView, CreateView, UpdateView, DetailView


# Create your views here.


class BooksHomePage(ListView):
    template_name = 'homepage.html'
    model = Book
    context_object_name = 'books'

class BookDetail(DetailView):
    model = Book
    template_name = "detail.html"
    success_url = reverse_lazy('HOME')

class AboutPage(TemplateView):
    template_name = 'about.html'

class AddBook(CreateView):
    model = Book
    template_name = 'crud/addbook.html'
    fields = ['title', 'author', 'description', 'language', 'publication_date', 'pages']
    success_url = reverse_lazy('HOME')

class UpdateBook(UpdateView):
    model = Book
    template_name = 'crud/update.html'
    fields = ['title', 'author', 'description', 'language', 'publication_date', 'pages']
    success_url = reverse_lazy('HOME')

class DeleteBook(DeleteView):
    model = Book
    template_name = 'crud/delete.html'
    success_url = reverse_lazy('HOME')
