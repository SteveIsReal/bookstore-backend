from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return str(self.name)

class Book(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    description = models.TextField(null=True)
    price = models.IntegerField()
    stock = models.IntegerField()
    coverUrl = models.ImageField(upload_to="cover/", null=True)
    likeCount = models.IntegerField(default=0)
    createAt = models.DateTimeField()
    updateAt = models.DateTimeField()
    categoryId = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f'{self.title} by {self.author}'