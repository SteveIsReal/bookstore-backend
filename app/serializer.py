from rest_framework import serializers
from .models import Book, Category 

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = [
            'id',
            'user',
            'title',
            'author',
            'description',
            'price',
            'stock',
            'coverUrl',
            'likeCount',
            'createAt',
            'updateAt',
            'categoryId'
        ]
        read_only_fields = ['createAt']



class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['user','id','name', 'description']
        read_only_fields = ['createAt']
