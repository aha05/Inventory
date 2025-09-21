from rest_framework import serializers

class InventorySummarySerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product = serializers.CharField()
    sku = serializers.CharField()
    category = serializers.CharField()
    warehouse = serializers.CharField()
    quantity = serializers.IntegerField()
    last_movement_date = serializers.DateField()
    stock_ages = serializers.IntegerField()


class SalesReportSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product = serializers.CharField()
    customer = serializers.CharField()
    date = serializers.DateField()
    quantity_sold = serializers.IntegerField()
    unit_price = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_sales = serializers.DecimalField(max_digits=12, decimal_places=2)


class PurchaseReportSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product = serializers.CharField()
    supplier = serializers.CharField()
    date = serializers.DateField()
    quantity_purchased = serializers.IntegerField()
    unit_cost = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_cost = serializers.DecimalField(max_digits=12, decimal_places=2)


class ProductMovementLogSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    product = serializers.CharField()
    movement_type = serializers.CharField()  # e.g. purchase, sale, transfer
    from_warehouse = serializers.CharField(allow_null=True)
    to_warehouse = serializers.CharField(allow_null=True)
    quantity = serializers.IntegerField()
    reference_number = serializers.CharField()
    movement_date = serializers.DateField()


class ProfitLossSerializer(serializers.Serializer):
    date_range = serializers.CharField()
    total_sales = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_purchases = serializers.DecimalField(max_digits=12, decimal_places=2)
    cost_of_goods_sold = serializers.DecimalField(max_digits=12, decimal_places=2)
    gross_profit = serializers.DecimalField(max_digits=12, decimal_places=2)
    expenses = serializers.DecimalField(max_digits=12, decimal_places=2)
    net_profit = serializers.DecimalField(max_digits=12, decimal_places=2)


class DashboardMetricsSerializer(serializers.Serializer):
    total_products = serializers.IntegerField()
    total_sales_today = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_purchases_today = serializers.DecimalField(max_digits=12, decimal_places=2)
    total_inventory_value = serializers.DecimalField(max_digits=12, decimal_places=2)
    low_stock_count = serializers.IntegerField()
    top_selling_products = serializers.ListField(
        child=serializers.DictField()
    )  # e.g. [{product_name, quantity_sold}]


class ReportExportRequestSerializer(serializers.Serializer):
    report_type = serializers.ChoiceField(choices=['sales', 'purchases', 'inventory', 'pnl', 'movement'])
    start_date = serializers.DateField()
    end_date = serializers.DateField()
    export_format = serializers.ChoiceField(choices=['csv', 'pdf'])



