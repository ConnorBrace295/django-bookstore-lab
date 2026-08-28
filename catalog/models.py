from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    author = models.CharField(max_length=150)
    published_date = models.DateField()
    cover_photo = models.ImageField(upload_to='covers/')

    def __str__(self):
        return self.title
