from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    rating = models.FloatField()
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.name 
    
    