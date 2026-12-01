from django.db import models

class Cars(models.Model):
  year = models.IntegerField(null=True)
  make = models.CharField(max_length=255)
  model = models.CharField(max_length=255)
  trimLevel = models.CharField(max_length=255, blank=True)