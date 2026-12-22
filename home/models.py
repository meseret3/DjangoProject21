from django.db import models

class Asset(models.Model):

    name = models.CharField(max_length=100)

    serial_number = models.CharField(max_length=100)

    category = models.CharField(max_length=100)

    status = models.CharField(max_length=50, default='Active')

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# Create your models here.
