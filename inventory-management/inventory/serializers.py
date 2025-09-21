from rest_framework import serializers
from .models import Warehouse, Stock, StockBatch, StockAlertConfig, StockAlertEvent, StockMovement


class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ['id', 'name', 'code', 'address', 'is_active', 'created_at', 'updated_at']


class StockBatchSerializer(serializers.ModelSerializer):    
    class Meta:
        model = StockBatch
        fields = ['id', 'product', 'warehouse', 'lot_number', 'expiry_date', 'quantity', 'received_at']


class StockSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stock
        fields = ['id', 'product', 'warehouse', 'quantity', 'reorder_point', 'updated_at']


class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = ['id', 'product', 'source_warehouse', 'dest_warehouse', 'batch', 'movement_type', 'quantity', 'unit_cost', 'note', 'reference', 'created_at']


class StockAlertConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockAlertConfig
        fields = ['id', 'product', 'warehouse', 'alert_type', 'low_stock_threshold', 'expiry_days_threshold', 'is_active', 'created_at']


class StockAlertEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockAlertEvent
        fields = ['id', 'product', 'warehouse', 'alert_type', 'current_quantity', 'batch', 'message', 'triggered_at', 'resolved_at']