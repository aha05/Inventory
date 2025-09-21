from rest_framework.viewsets import ModelViewSet
from rest_framework import status
from .serializers import (SupplierSerializer, PurchaseOrderSerializer, PurchaseItemSerializer, 
                          CustomerSerializer, SalesOrderSerializer, SalesItemSerializer)
from .models import (Supplier, PurchaseOrder, PurchaseItem, 
                     Customer, SalesOrder, SalesItem)
from .pagination import DefaultPagination
from rest_framework.response import Response


class SupplierViewSet(ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    pagination_class = DefaultPagination


class PurchaseOrderViewSet(ModelViewSet):
    queryset = PurchaseOrder.objects.all()
    serializer_class = PurchaseOrderSerializer
    pagination_class = DefaultPagination

    def update(self, request, *args, **kwargs):
        purchase = self.get_object()
        if purchase.status == "received":
            return Response({"error": ["Received purchases cannot be updated."]}, status=status.HTTP_400_BAD_REQUEST)
        return super().update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        purchase = self.get_object()
        if purchase.status == "received":
            return Response({"error": ["Received purchases cannot be deleted."]}, status=status.HTTP_400_BAD_REQUEST)
        return super().destroy(request, *args, **kwargs)


class PurchaseItemViewSet(ModelViewSet):
    queryset = PurchaseItem.objects.all()
    serializer_class = PurchaseItemSerializer
    pagination_class = DefaultPagination


class CustomerViewSet(ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer
    pagination_class = DefaultPagination


class SalesOrderViewSet(ModelViewSet):
    queryset = SalesOrder.objects.all()
    serializer_class = SalesOrderSerializer
    pagination_class = DefaultPagination


class SalesItemViewSet(ModelViewSet):
    queryset = SalesItem.objects.all()
    serializer_class = SalesItemSerializer
    pagination_class = DefaultPagination

