from django.urls import path
from . import views

urlpatterns = [
    path('', views.books_index, name='books_index'),
    path('writers', views.writers, name='writers'),
    path('books', views.books, name='books'),
    path('writers/<str:name>', views.writer_info, name='writer_info'),
    path('books/<int:place>', views.book_by_place, name='book_by_place'),
    path('books/<slug:book_slug>', views.book_by_slug, name='book_by_slug'),
]