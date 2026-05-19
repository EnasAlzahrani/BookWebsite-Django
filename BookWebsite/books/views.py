from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Book, Review
from .serializers import BookSerializer, ReviewSerializer
from django.shortcuts import get_object_or_404

#----Book Management----
@api_view(['GET', 'POST'])
#/api/books/
def book_list_create(request):

    # list all books
    if request.method == 'GET':
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)

    # add a new book ( admin only )
    elif request.method == 'POST':
        if not request.user.is_authenticated or not request.user.is_staff:
            return Response({'error': 'Admin only.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
#/api/books/<id>/
def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    # retrieve a specific book with its details
    if request.method == 'GET':
        serializer = BookSerializer(book)
        return Response(serializer.data)

    # edit a book ( admin only )
    elif request.method == 'PUT':
        if not request.user.is_authenticated or not request.user.is_staff:
            return Response({'error': 'Admin only.'}, status=status.HTTP_403_FORBIDDEN)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # delete a book ( admin only )
    elif request.method == 'DELETE':
        if not request.user.is_authenticated or not request.user.is_staff:
            return Response({'error': 'Admin only.'}, status=status.HTTP_403_FORBIDDEN)
        book.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# ----Review Management----
@api_view(['GET', 'POST'])
# /api/books/<book_id>/reviews/
def review_list_create(request, book_id):
    book = get_object_or_404(Book, pk=book_id)

    # list all reviews for a book
    if request.method == 'GET':
        reviews = Review.objects.filter(book=book)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

    # add review to a book ( authenticated users only )
    elif request.method == 'POST':
        if not request.user.is_authenticated:
            return Response({'error': 'Login required.'}, status=status.HTTP_401_UNAUTHORIZED)
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(book=book, user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
#/api/reviews/<id>/
def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)

    if review.user != request.user:
        return Response({'error': 'You can only modify your own reviews.'}, status=status.HTTP_403_FORBIDDEN)

    # edit a review ( owner of review only )
    if request.method == 'PUT':
        serializer = ReviewSerializer(review, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # delete a review ( owner of review only )
    elif request.method == 'DELETE':
        review.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

