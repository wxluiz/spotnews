from news.models import Category
from rest_framework import viewsets
from news_rest.serializers.category_serializer import CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    serializer_class = CategorySerializer

    queryset = Category.objects.all()
