from django.apps import apps
from django.conf import settings
from rest_framework import serializers
from .models import Supplier, PurchaseOrder, PurchaseItem, Customer, SalesOrder, SalesItem


Product = apps.get_model(settings.INVENTORY_PRODUCT_MODEL)

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = ['id', 'name', 'contact_person', 'phone', 'email', 'address']


class PurchaseOrderSerializer(serializers.ModelSerializer):
    display_name = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = PurchaseOrder
        fields = ['id', 'supplier', 'order_date', 'display_name', 'reference_number', 'status']
    
    def get_display_name(self, obj):
        return str(obj)  # calls your __str__ method


class PurchaseItemSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all()
    )
    product_name = serializers.SerializerMethodField(read_only=True)
    subtotal = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = PurchaseItem
        fields = ['id', 'purchase_order', 'product', 'product_name', 
                  'quantity_ordered', 'quantity_received', 'unit_price', 'subtotal']

    def get_product_name(self, obj):
        return obj.product.name if obj.product else None

    def get_subtotal(self, obj):
        try:
            return obj.quantity_ordered * obj.unit_price
        except (TypeError, ValueError):
            return 0

    def validate(self, data):
        quantity_ordered = data.get('quantity_ordered')
        quantity_received = data.get('quantity_received', 0)

        if quantity_received and quantity_ordered and quantity_received > quantity_ordered:
            raise serializers.ValidationError("Received quantity cannot be greater than ordered.")

        return data


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'contact_person', 'phone', 'email', 'address']


class SalesOrderSerializer(serializers.ModelSerializer):

    class Meta:
        model = SalesOrder
        fields = ['id', 'customer', 'order_date', 'reference_number', 'status']


class SalesItemSerializer(serializers.ModelSerializer):
    product = serializers.PrimaryKeyRelatedField(
        queryset=Product.objects.all()
    )
    product_name = serializers.SerializerMethodField(read_only=True)
    subtotal = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = SalesItem
        fields = ['id', 'sales_order', 'product', 'product_name', 
                  'quantity', 'unit_price', 'subtotal']

    def get_product_name(self, obj):
        return obj.product.name if obj.product else None

    def get_subtotal(self, obj):
        try:
            return obj.quantity * obj.unit_price
        except (TypeError, ValueError):
            return 0