from django.urls import path
from .views import book_list_create, book_detail, review_list_create, review_detail

urlpatterns = [
    path('api/books/',                          book_list_create,    name='book-list-create'),
    path('api/books/<int:pk>/',                 book_detail,         name='book-detail'),
    path('api/books/<int:book_id>/reviews/',    review_list_create,  name='review-list-create'),
    path('api/reviews/<int:pk>/',               review_detail,       name='review-detail'),
]