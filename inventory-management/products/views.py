from rest_framework.viewsets import ModelViewSet  
from rest_framework.permissions import IsAdminUser
from .models import Product, Category, Brand, ProductImage, UnitOfMeasure
from .serializers import ProductSerializer, CategorySerializer, BrandSerializer, ProductImageSerializer, UnitOfMeasureSerializer
from .pagination import DefaultPagination


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = DefaultPagination  # Use custom pagination
    permission_classes = [IsAdminUser]


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()  
    serializer_class = CategorySerializer
    pagination_class = DefaultPagination
    permission_classes = [IsAdminUser]


class BrandViewSet(ModelViewSet):
    queryset = Brand.objects.all()  
    serializer_class = BrandSerializer  
    pagination_class = DefaultPagination
    permission_classes = [IsAdminUser]


class ProductImageViewSet(ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    pagination_class = DefaultPagination
    permission_classes = [IsAdminUser]


class UnitOfMeasureViewSet(ModelViewSet):
    queryset = UnitOfMeasure.objects.all()  
    serializer_class = UnitOfMeasureSerializer  
    pagination_class = DefaultPagination
    permission_classes = [IsAdminUser] 