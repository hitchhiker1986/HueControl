from django.db import models

# Create your models here.

class Bridge(models.Model):
    ip = models.CharField(max_length=15)
    username = models.CharField(max_length=50)
