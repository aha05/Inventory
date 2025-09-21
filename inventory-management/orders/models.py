from decimal import Decimal
from django.db import models
from django.conf import settings
import uuid


class Supplier(models.Model):
    name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=64)
    email = models.EmailField()
    address = models.TextField()

    def __str__(self):
        return self.name


class PurchaseOrder(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    order_date = models.DateField(auto_now_add=True)
    reference_number = models.CharField(max_length=64, unique=True, editable=False)
    status = models.CharField(
        max_length=32,
        choices=[('draft', 'Draft'), ('partial', 'Partially Received'), ('received', 'Fully Received')],
        default='draft'
    )

    def save(self, *args, **kwargs):
        if not self.reference_number:  # only generate on creation
            self.reference_number = f"PO{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference_number} from {self.supplier.name}"


class PurchaseItem(models.Model):
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE)
    quantity_ordered = models.DecimalField(max_digits=12, decimal_places=2)
    quantity_received = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('purchase_order', 'product')

    def subtotal(self):
        return self.quantity_ordered * self.unit_price
    
    def __str__(self):
        return f"{self.product.name} - {self.quantity_ordered} pcs"


class Customer(models.Model):
    name = models.CharField(max_length=255)
    contact_person = models.CharField(max_length=255)
    phone = models.CharField(max_length=64)
    email = models.EmailField()
    address = models.TextField()

    def __str__(self):
        return self.name


class SalesOrder(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    order_date = models.DateField(auto_now_add=True)
    reference_number = models.CharField(max_length=64, unique=True, editable=False)
    status = models.CharField(
        max_length=32,
        choices=[('draft', 'Draft'), ('issued', 'Issued'), ('paid', 'Paid')],
        default='draft'
    )

    @property
    def total_before_tax(self):
        return sum(item.subtotal() for item in self.items.all())

    @property
    def tax_amount(self):
        return self.total_before_tax * Decimal('0.15')  # Example 15% VAT

    @property
    def grand_total(self):
        return self.total_before_tax + self.tax_amount
    
    def save(self, *args, **kwargs):
        if not self.reference_number:  # only generate on creation
            self.reference_number = f"SO{uuid.uuid4().hex[:10].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"SO-{self.reference_number} to {self.customer.name}"


class SalesItem(models.Model):
    sales_order = models.ForeignKey(SalesOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(settings.INVENTORY_PRODUCT_MODEL, on_delete=models.CASCADE)
    quantity = models.DecimalField(max_digits=12, decimal_places=2)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ('sales_order', 'product')

    def subtotal(self):
        return self.quantity * self.unit_price
    
    def __str__(self):
        return f"{self.product.name} - {self.quantity} pcs"