from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    watchlist = models.ManyToManyField("Auction")


class Auction(models.Model):

    categories = [

        ("Electronics", "Electronics"),
        ("Motors", "Motors"),
        ("Home & Garden", "Home & Garden"),
        ("Clothing, Shoes & Accessories", "Clothing, Shoes & Accessories"),
        ("Sports", "Sports"),
        ("Health & Beauty", "Health & Beauty"),
        ("Toys", "Toys"),
        ("Business & Industrial", "Business & Industrial"),
        ("Other", "Other"),
    ]
    listing = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=64)
    listing_user = models.ForeignKey("User", related_name="listing_user" ,on_delete=models.CASCADE)
    image_url = models.URLField(default='https://cdn3.iconfinder.com/data/icons/meteocons/512/n-a-1024.png')
    category = models.CharField(choices=categories, null=False, max_length=64)
    starting_price = models.FloatField(null=False, blank=True)
    current_price = models.FloatField(null=False, default=starting_price)
    description = models.TextField(null=True)
    winner = models.ForeignKey("User", related_name="winner" ,null=True, blank=True, on_delete=models.SET_NULL)
    active = models.IntegerField(default=1)


class Comment(models.Model):
    comment = models.BigAutoField(primary_key=True)
    auction = models.ForeignKey("Auction", on_delete=models.CASCADE)
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    comment_text = models.TextField(null=False)


class Bid(models.Model):
    bid = models.BigAutoField(primary_key=True)
    auction = models.ForeignKey("Auction", on_delete=models.CASCADE)
    user = models.ForeignKey("User", on_delete=models.CASCADE)
    bid_value = models.FloatField(null=False)
    time = models.DateTimeField(blank=False, auto_now_add=True, editable=False)


