from datetime import date, timedelta
from decimal import Decimal
from orders.models import SalesOrder
from inventory.models import Stock
from django.db.models import F

def get_kpi_summary():
    today = date.today()
    week_ago = today - timedelta(days=7)

    orders = SalesOrder.objects.filter(
        order_date__range=(week_ago, today),
        status__in=['issued', 'paid']
    ).prefetch_related('items')  # if you have related items, this helps performance

    total_sales = sum(order.grand_total for order in orders)
    total_orders = orders.count()

    low_stock_items = Stock.objects.filter(
        reorder_point__isnull=False,
        quantity__lte=F('reorder_point')
    ).count()

    return {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "low_stock_items": low_stock_items
    }

def get_daily_sales(days=7):
    today = date.today()
    start_date = today - timedelta(days=days - 1)

    orders = SalesOrder.objects.filter(
        order_date__range=(start_date, today),
        status__in=['issued', 'paid']
    ).prefetch_related('items')

    daily_sales = {}

    for order in orders:
        day = order.order_date
        daily_sales.setdefault(day, Decimal('0.00'))
        daily_sales[day] += order.grand_total

    # Convert to sorted list of dicts
    return [
        {"date": day, "total_sales": total_sales}
        for day, total_sales in sorted(daily_sales.items())
    ]
