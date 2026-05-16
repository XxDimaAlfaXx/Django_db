from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Post(models. Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='post_images/', null=True, blank=True)
    published_date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    create_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return f'Пост: {self.title} від {self.author.username} -{self.create_at.strftime('%H:%M - %d-%m-%Y')}'
    

class Comment(models.Model):
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Коментар від {self.author.username} до посту "{self.post.title}" - {self.created_at.strftime("%H:%M - %d-%m-%Y")}'