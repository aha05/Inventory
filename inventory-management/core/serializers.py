from rest_framework import serializers
from inventory.models import StockAlertConfig
from products.models import Product, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]

class ProductStockSerializer(serializers.ModelSerializer):
    price = serializers.DecimalField(source="default_price", max_digits=10, decimal_places=2)
    stock = serializers.SerializerMethodField()
    status = serializers.SerializerMethodField()
    category = CategorySerializer(read_only=True) 
    
    class Meta:
        model = Product
        fields = ["id", "name", "sku", "slug", "category", "brand", "description", "cost_price", "unit_of_measure", "price", "track_inventory", "is_active", "stock", "status"]

    def get_stock(self, obj):
        stock_qs = obj.stock.all() 
        total = sum([s.quantity for s in stock_qs])
        return total

    def get_status(self, obj):
        # Default status
        status = "active"

        # Check low stock alert
        alert_config = StockAlertConfig.objects.filter(
            product=obj,
            alert_type=StockAlertConfig.LOW_STOCK,
            is_active=True
        ).first()

        if alert_config and obj.quantity <= alert_config.low_stock_threshold:
            status = "low stock"

        return status
