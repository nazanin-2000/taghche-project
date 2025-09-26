from django.contrib import admin
from .models import Book, Author, Publisher, BookFile, Review, Order, OrderItem, Basket_Item

admin.site.register([Book, Author, Publisher, BookFile, Review, Order, OrderItem, Basket_Item])
