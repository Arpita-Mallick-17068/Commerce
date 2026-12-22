from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass
class Listings(models.Model):
   title=models.CharField(max_length=64)
   description=models.TextField()
   price= models.DecimalField(max_digits=10, decimal_places=2)
   image_url = models.URLField(max_length=1000, blank=True, null=True)
   watchlist = models.ManyToManyField(User, blank=True, related_name="watchlist_listings")
   owner= models.ForeignKey(User, on_delete=models.CASCADE)
   is_active=models.BooleanField(default=True)
   def __str__(self):
        return f"{self.title}"

class Bids(models.Model): 
    amount= models.DecimalField(max_digits=10,decimal_places=2)
    listing=models.ForeignKey(Listings,related_name="bids",on_delete=models.CASCADE)
    user=models.ForeignKey(User,related_name="bids",on_delete=models.CASCADE)
    def __str__(self):
       return f"{self.user} bids {self.amount} in {self.listing} item"
# Create your models here.
