from django.db import models
from django.contrib.auth.models import User


class Recipe(models.Model):
    title= models.CharField(max_length=200)
    ingredients = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to = 'recipes_images/')
    date_added = models.DateTimeField(auto_now_add=True)
    cooking_time = models.CharField(max_length=10, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']
