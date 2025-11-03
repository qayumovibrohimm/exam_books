from django.urls import path
from .views import BooksHomePage, AddBook, UpdateBook, DeleteBook, BookDetail, AboutPage

urlpatterns = [
path("", BooksHomePage.as_view(), name='HOME'),
    path("about/", AboutPage.as_view(), name="ABOUT"),
    path("addbook/", AddBook.as_view(), name='Add new book'),
    path("update/<int:pk>/", UpdateBook.as_view(), name='Update existing book'),
    path("delete/<int:pk>/", DeleteBook.as_view(), name='Delete'),
    path("detail/<int:pk>/", BookDetail.as_view(), name='Book detail'),
]