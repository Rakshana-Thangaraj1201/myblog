from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    profile_pic = models.ImageField(upload_to='profile/', default='default.png')

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/', blank=True, null=True)

    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='posts'   # ✅ ADD THIS
    )

    likes = models.ManyToManyField(
        User, 
        blank=True,
        related_name='liked_posts'   # ✅ ADD THIS
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def total_likes(self):
        return self.likes.count()

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
