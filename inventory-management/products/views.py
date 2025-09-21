from rest_framework.viewsets import ModelViewSet  
from .models import Product, Category, Brand, ProductImage, UnitOfMeasure
from .serializers import ProductSerializer, CategorySerializer, BrandSerializer, ProductImageSerializer, UnitOfMeasureSerializer
from .pagination import DefaultPagination


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = DefaultPagination  # Use custom pagination


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()  
    serializer_class = CategorySerializer
    pagination_class = DefaultPagination


class BrandViewSet(ModelViewSet):
    queryset = Brand.objects.all()  
    serializer_class = BrandSerializer  
    pagination_class = DefaultPagination

class ProductImageViewSet(ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    pagination_class = DefaultPagination


class UnitOfMeasureViewSet(ModelViewSet):
    queryset = UnitOfMeasure.objects.all()  
    serializer_class = UnitOfMeasureSerializer  
    pagination_class = DefaultPagination 