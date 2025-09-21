from django.urls import path 
from rest_framework_nested import routers
from . import views

router = routers.DefaultRouter()
router.register('reports', views.ReportViewSet, basename='report')


urlpatterns = router.urls 