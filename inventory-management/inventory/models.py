from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone


class Warehouse(models.Model):
    code = models.CharField(max_length=32, unique=True, editable=False)
    name = models.CharField(max_length=255)
    address = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["code"]
    
    def save(self, *args, **kwargs):
        if not self.code:
            last = Warehouse.objects.order_by("-id").first()
            next_number = 1 if not last else int(last.code.split("-")[-1]) + 1
            self.code = f"WH-{next_number:04d}"  # WH-0001, WH-0002
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} — {self.name}"
    

class StockBatch(models.Model):
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE, related_name="batches")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name="batches")
    lot_number = models.CharField(max_length=64, blank=True)  # use if your suppliers give lot ids
    expiry_date = models.DateField(null=True, blank=True)
    quantity = models.DecimalField(
        max_digits=12, decimal_places=3, default=0,
        validators=[MinValueValidator(0)]
    )
    received_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = [("product", "warehouse", "lot_number")]
        indexes = [
            models.Index(fields=["product", "warehouse"]),
            models.Index(fields=["expiry_date"]),
        ]

    def __str__(self):
        return f"{self.product} @ {self.warehouse} (lot={self.lot_number or '-'})"


class Stock(models.Model):
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE, related_name="stock")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name="stock")
    quantity = models.DecimalField(
        max_digits=12, decimal_places=3, default=0,
        validators=[MinValueValidator(0)]
    )
    reorder_point = models.DecimalField(
        max_digits=12, decimal_places=3, null=True, blank=True,
        help_text="Trigger low-stock alert when quantity falls at or below this level."
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = [("product", "warehouse")]
        indexes = [
            models.Index(fields=["product", "warehouse"]),
        ]

    def __str__(self):
        return f"{self.product} @ {self.warehouse}: {self.quantity}"
    

class StockMovement(models.Model):
    IN = "IN"
    OUT = "OUT"
    ADJUSTMENT = "ADJ"
    TRANSFER = "TRN"
    MOVEMENT_TYPES = [
        (IN, "Stock In"),
        (OUT, "Stock Out"),
        (ADJUSTMENT, "Adjustment"),
        (TRANSFER, "Transfer"),
    ]
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.PROTECT, related_name="movements")
    source_warehouse = models.ForeignKey(
        Warehouse, on_delete=models.PROTECT, null=True, blank=True,
        related_name="outgoing_movements"
    )
    dest_warehouse = models.ForeignKey(
        Warehouse, on_delete=models.PROTECT, null=True, blank=True,
        related_name="incoming_movements"
    )
    batch = models.ForeignKey(
        StockBatch, on_delete=models.SET_NULL, null=True, blank=True,
        help_text="Optional: link to a specific batch if applicable."
    )
    movement_type = models.CharField(max_length=3, choices=MOVEMENT_TYPES)
    quantity = models.DecimalField(max_digits=12, decimal_places=3, validators=[MinValueValidator(0.0001)])
    unit_cost = models.DecimalField(
        max_digits=12, decimal_places=4, null=True, blank=True,
        help_text="Optional: purchase or moving cost per unit for margin/costing."
    )
    reference = models.CharField(max_length=128, blank=True)
    note = models.TextField(blank=True)
    performed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["product"]),
            models.Index(fields=["movement_type"]),
            models.Index(fields=["created_at"]),
        ]
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.movement_type} {self.quantity} {self.product} ({self.source_warehouse} → {self.dest_warehouse})"


class StockAlertConfig(models.Model):
    LOW_STOCK = "LOW_STOCK"
    EXPIRY = "EXPIRY"
    ALERT_TYPES = [
        (LOW_STOCK, "Low Stock"),
        (EXPIRY, "Expiry"),
    ]
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE, related_name="alert_configs")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, null=True, blank=True, related_name="alert_configs")
    alert_type = models.CharField(max_length=16, choices=ALERT_TYPES)
    low_stock_threshold = models.DecimalField(
        max_digits=12, decimal_places=3, null=True, blank=True
    )
    expiry_days_threshold = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [("product", "warehouse", "alert_type")]

    def __str__(self):
        scope = self.warehouse.code if self.warehouse else "ALL warehouses"
        return f"{self.alert_type} config for {self.product} @ {scope}"


class StockAlertEvent(models.Model):
    LOW_STOCK = "LOW_STOCK"
    EXPIRY = "EXPIRY"
    ALERT_TYPES = [
        (LOW_STOCK, "Low Stock"),
        (EXPIRY, "Expiry"),
    ]
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE, related_name="alerts")
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name="alerts")
    alert_type = models.CharField(max_length=16, choices=ALERT_TYPES)
    current_quantity = models.DecimalField(max_digits=12, decimal_places=3, null=True, blank=True)
    batch = models.ForeignKey(StockBatch, on_delete=models.SET_NULL, null=True, blank=True,
                              help_text="For expiry alerts, include the affected batch.")
    message = models.TextField(blank=True)
    triggered_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=["product", "warehouse", "alert_type"]),
            models.Index(fields=["triggered_at"]),
        ]
        ordering = ["-triggered_at"]

    def __str__(self):
        return f"{self.alert_type} for {self.product} @ {self.warehouse} ({self.triggered_at:%Y-%m-%d %H:%M})"

