from rest_framework import serializers
from .models import Book, Review


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'description']


class ReviewSerializer(serializers.ModelSerializer):
    # These are set automatically, not by the user
    user = serializers.StringRelatedField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'book', 'user', 'rating', 'comment', 'created_at']
        # fields that can not be written by user
        read_only_fields = ['book', 'user', 'created_at']

    # We want the rating to be between 1 and 5
    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value