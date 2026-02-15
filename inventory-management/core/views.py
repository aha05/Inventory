from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.permissions import IsAdminUser
from inventory.models import Stock
from products.models import Product
from .serializers import ProductStockSerializer
from django.db.models import Prefetch

class ProductStockViewSet(ReadOnlyModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductStockSerializer
    permission_classes = [IsAdminUser]