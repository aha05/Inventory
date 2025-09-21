from django.urls import path 
from rest_framework_nested import routers
from . import views

router = routers.DefaultRouter()
router.register('warehouses', views.WarehouseViewSet)
router.register('stock-batches', views.StockBatchViewSet)
router.register('stocks', views.StockViewSet)
router.register('stock-moments', views.StockMovementViewSet)
router.register('stock-alert-configs', views.StockAlertConfigViewSet)
router.register('stock-alert-events', views.StockAlertEventViewSet)


urlpatterns = router.urls 