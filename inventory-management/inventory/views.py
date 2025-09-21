from rest_framework.viewsets import ModelViewSet 
from .models import Warehouse, Stock, StockBatch, StockAlertConfig, StockAlertEvent, StockMovement
from .serializers import WarehouseSerializer, StockSerializer, StockBatchSerializer, StockAlertConfigSerializer, StockAlertEventSerializer, StockMovementSerializer
from .pagination import DefaultPagination

class WarehouseViewSet(ModelViewSet):
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    pagination_class = DefaultPagination  # Use custom pagination


class StockBatchViewSet(ModelViewSet):
    queryset = StockBatch.objects.all()
    serializer_class = StockBatchSerializer
    pagination_class = DefaultPagination  # Use custom pagination


class StockViewSet(ModelViewSet):
    queryset = Stock.objects.all()
    serializer_class = StockSerializer
    pagination_class = DefaultPagination  # Use custom pagination


class StockMovementViewSet(ModelViewSet):
    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer
    pagination_class = DefaultPagination  # Use custom pagination   


class StockAlertConfigViewSet(ModelViewSet):
    queryset = StockAlertConfig.objects.all()
    serializer_class = StockAlertConfigSerializer
    pagination_class = DefaultPagination  # Use custom pagination


class StockAlertEventViewSet(ModelViewSet):
    queryset = StockAlertEvent.objects.all()
    serializer_class = StockAlertEventSerializer
    pagination_class = DefaultPagination  # Use custom pagination


