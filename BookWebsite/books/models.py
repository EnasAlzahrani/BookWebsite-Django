from django.conf import settings
from django.db import models




class Book(models.Model):
   title = models.CharField(max_length=100)
   author = models.CharField(max_length=100)
   description = models.TextField()
   def __str__(self):
       return self.title

class Review(models.Model):
   book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='reviews')
   user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
   rating = models.IntegerField()
   comment = models.TextField()
   created_at = models.DateTimeField(auto_now_add=True)
   def __str__(self):
       return f"{self.user} review on {self.book}"
