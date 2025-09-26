from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Book, Author, Publisher, Review, Basket_Item, Order, OrderItem
from .serializers import BookSerializer, AuthorSerializer, PublisherSerializer


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.prefetch_related('authors','categories','tags','files').all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filter_backends = [ SearchFilter, OrderingFilter]
    filterset_fields = ['publisher','categories','is_free','language']
    search_fields = ['title','description','authors__name','publisher__name']
    ordering_fields = ['publish_date','price']

class AuthorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    

class PublisherViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Publisher.objects.all()
    serializer_class = PublisherSerializer