from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass
class Listings(models.Model):
   title=models.CharField(max_length=64)
   description=models.TextField()
   price= models.DecimalField(max_digits=10, decimal_places=2)
   image_url = models.CharField(max_length=1000, blank=True, null=True)
# Create your models here.
