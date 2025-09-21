from django.urls import path 
from rest_framework_nested import routers
from . import views

router = routers.DefaultRouter()
router.register('products', views.ProductViewSet)
router.register('categories', views.CategoryViewSet)
router.register('brands', views.BrandViewSet)
router.register('unit-of-measures', views.UnitOfMeasureViewSet)

product_router = routers.NestedDefaultRouter(router, 'products', lookup='product')
product_router.register('images', views.ProductImageViewSet, basename='product-images') 

urlpatterns = router.urls + product_router.urls