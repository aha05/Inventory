from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from rest_framework import status
from .services import get_kpi_summary, get_daily_sales
from .serializers import KPISummarySerializer, DailySalesSerializer

class KPISummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        data = get_kpi_summary()
        serializer = KPISummarySerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)

class DailySalesView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        data = get_daily_sales()
        serializer = DailySalesSerializer(data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
