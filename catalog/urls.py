from django.urls import path
from . import views

urlpatterns = [
    path('', views.author_list, name='author_list'),
    path('author/add/', views.add_author, name='add_author'), # Add this
    path('author/<int:author_id>/', views.author_books, name='author_books'),
    path('author/edit/<int:author_id>/', views.edit_author, name='edit_author'),
    path('author/delete/<int:author_id>/', views.delete_author, name='delete_author'), # Add this
]