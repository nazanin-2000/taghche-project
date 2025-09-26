from django.db import models
from django.conf import settings
from django.utils.text import slugify
from django.contrib.auth.models import User


class Publisher(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=200, unique=True)
    website = models.URLField(blank=True, null=True)
    description = models.TextField(blank=True)


class Author(models.Model): 
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=200, unique=True)


class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)


class Book(models.Model):
    format = [('ebook','Ebook'),('audio','Audiobook'),('magazine','Magazine')]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=400, unique=True, blank=True)
    description = models.TextField()
    publisher = models.ForeignKey(to=Publisher, on_delete=models.CASCADE)
    authours = models.ManyToManyField(to=Author, related_name="books")
    categories = models.ForeignKey(to=Category, on_delete=models.CASCADE)
    tag = models.ForeignKey(to=Tag, related_name="books", blank=True, on_delete=models.CASCADE)
    language = models.CharField(max_length=100, default="fa")
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_free = models.BooleanField(default=False)
    publish_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    

class BookFile(models.Model):
    FILE_TYPE = [('epub','epub'),('pdf','pdf'),('mp3','mp3'),('sample','sample')]
    book = models.ForeignKey(Book, related_name='files', on_delete=models.CASCADE)
    file = models.FileField(upload_to='books/')
    file_type = models.CharField(max_length=20, choices=FILE_TYPE)
    is_sample = models.BooleanField(default=False)
    size = models.PositiveIntegerField(null=True, blank=True)


class Review(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(to=Book,related_name='reviews', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Basket_Item(models.Model):
    user= models.ForeignKey(to=User, related_name="basket_item", on_delete=models.CASCADE)
    book= models.ForeignKey(to=Book, on_delete=models.CASCADE)
    quantity= models.PositiveIntegerField(default=1)
    created_at= models.DateTimeField(auto_now_add=True)


class Order(models.Model):
    STATUS = [('pending','pending'), ('paid','paid'), ('cancelled','cancelled')]
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.PROTECT)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)



class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    price = models.DecimalField(decimal_places=1, max_digits=10)
    duration_days = models.PositiveIntegerField()
    description = models.TextField(blank=True)



class UserSubscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.CASCADE)
    start = models.DateTimeField()
    end = models.DateTimeField()
    active = models.BooleanField(default=True)

