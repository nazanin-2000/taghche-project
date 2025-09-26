from rest_framework import serializers
from .models import Book, Author, Publisher, Category, BookFile, Review, Basket_Item, Order, OrderItem


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model= Author
        fields= ['id','name','bio']


class PublisherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publisher
        fields = ['id','name','website','description']


class BookFileSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookFile
        fields = ['id','file','file_type','is_sample']


class BookSerializer(serializers.ModelSerializer):
    authors = AuthorSerializer(many=True, read_only=True)
    publisher = PublisherSerializer(read_only=True)
    files = BookFileSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()


class Meta:
        model = Book
        fields = ['id','title','slug','description','authors','publisher',
                  'categories','tags','language','price','is_free','publish_date','files','average_rating']


