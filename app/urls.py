from django.urls import path, include
from rest_framework import routers
from .views import BookViewset, CategoryViewset

router = routers.DefaultRouter()
router.register(r'book', BookViewset)
router.register(r'book-category', CategoryViewset)

urlpatterns = [
    path('', include(router.urls))
]