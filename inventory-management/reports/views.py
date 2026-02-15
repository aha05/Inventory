from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from .serializers import (
    InventorySummarySerializer, SalesReportSerializer, PurchaseReportSerializer,
    ProductMovementLogSerializer, ProfitLossSerializer, DashboardMetricsSerializer
)
from .services import (
    inventory, sales, purchases, movement, pnl, dashboard
)

class ReportViewSet(ViewSet):
    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def inventory(self, request):
        data = inventory.get_inventory_summary()
        return Response(InventorySummarySerializer(data, many=True).data)

    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def sales(self, request):
        start = request.query_params.get("start_date")
        end = request.query_params.get("end_date")
        data = sales.get_sales_report(start, end)
        return Response(SalesReportSerializer(data, many=True).data)

    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def purchases(self, request):
        start = request.query_params.get("start_date")
        end = request.query_params.get("end_date")
        data = purchases.get_purchase_report(start, end)
        return Response(PurchaseReportSerializer(data, many=True).data)

    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def movement(self, request):
        start = request.query_params.get("start_date")
        end = request.query_params.get("end_date")
        data = movement.get_movement_log(start, end)
        return Response(ProductMovementLogSerializer(data, many=True).data)

    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def pnl(self, request):
        start = request.query_params.get("start_date")
        end = request.query_params.get("end_date")
        data = pnl.get_pnl_summary(start, end)
        return Response(ProfitLossSerializer(data).data)

    @action(detail=False, methods=["get"], permission_classes = [IsAdminUser])
    def dashboard(self, request):
        data = dashboard.get_dashboard_metrics()
        return Response(DashboardMetricsSerializer(data).data)
