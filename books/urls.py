from django.urls import path
from books.views import BookViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register("",BookViewSet)
urlpatterns = [ 
   
] + router.urls
