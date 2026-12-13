from django.db import models

# Create your models here.

class Movie(models.Model):
    title = models.CharField(max_length=200)
    director = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    rating = models.FloatField()
    duration = models.PositiveIntegerField()
    ticket_price = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return self.title