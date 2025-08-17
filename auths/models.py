from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
    

class Tweet(models.Model):
    CATEGORY_CHOICES = [
        ('movie', 'Movie'),
        ('photo', 'Photo'),
        ('sports', 'Sports'),
        ('game', 'Game'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=40)
    description = models.TextField(max_length=200, default="")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='movie')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.user.username}-{self.text[:10]}'


    
class Comment(models.Model):
    tweet = models.ForeignKey(Tweet, related_name="comments", on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)