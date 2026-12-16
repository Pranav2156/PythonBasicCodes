from django.urls import path
from .views import *

urlpatterns = [
    path(
        '',
        BookListView.as_view(),
        name = 'book_list'
    ),
    path(
        'add/',
        BookCreateView.as_view(),
        name = "Book_Add"
    ),
    path(
        'edit/<int:pk>/',
        BookUpdateView.as_view(),
        name = 'Book_Edit'
    ),
    path(
        'delete/<int:pk>/',
        BookDeleteView.as_view(),
        name = "Book_Delete"
    )

]