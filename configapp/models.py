from django.db import models

class Actor(models.Model):
    name = models.CharField(max_length=150)
    birthdate = models.DateField()

    def __str__(self):
        return self.name


class Movie(models.Model):
    name = models.CharField(max_length=150)
    year = models.IntegerField()
    genre = models.CharField(max_length=50)
    actor = models.ManyToManyField(Actor)

    def __str__(self):
        return self.name