from django.urls import path
from .views import KPISummaryView, DailySalesView

urlpatterns = [
    path('kpi/', KPISummaryView.as_view(), name='dashboard-kpi'),
    path('sales-daily/', DailySalesView.as_view(), name='dashboard-daily-sales'),
]
