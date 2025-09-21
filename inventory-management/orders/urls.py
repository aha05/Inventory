from django.urls import path 
from rest_framework_nested import routers
from . import views

router = routers.DefaultRouter()
router.register('suppliers', views.SupplierViewSet)
router.register('purchases', views.PurchaseOrderViewSet)
router.register('purchase-items', views.PurchaseItemViewSet)
router.register('customers', views.CustomerViewSet)
router.register('sales', views.SalesOrderViewSet)
router.register('sales-items', views.SalesItemViewSet)


urlpatterns = router.urls 