from django.urls import path
from . import views

urlpatterns = [
    path('', views.BookListView.as_view(), name='book_list'),
    path('<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('new/', views.create_book, name='create_book'),
    path('<int:pk>/edit/', views.update_book, name='update_book'),
    path('<int:pk>/delete/', views.delete_book, name='delete_book'),
    path('authors/', views.AuthorListView.as_view(), name='author_list'),
    path('authors/add/', views.add_author, name='add_author'),
]