from rest_framework import viewsets, filters, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from .models import Province, PoliceStation, ProcedureType, AppointmentSlot, LoteStatus
from .serializers import (
    ProvinceSerializer, 
    PoliceStationSerializer,
    ProcedureTypeSerializer,
    AppointmentSlotSerializer,
    LoteStatusSerializer
)
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q

class ProvinceViewSet(viewsets.ModelViewSet):
    queryset = Province.objects.filter(is_active=True)
    serializer_class = ProvinceSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'code']

class PoliceStationViewSet(viewsets.ModelViewSet):
    queryset = PoliceStation.objects.filter(is_active=True)
    serializer_class = PoliceStationSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['province']
    search_fields = ['name', 'code', 'address']

class ProcedureTypeViewSet(viewsets.ModelViewSet):
    queryset = ProcedureType.objects.filter(is_active=True)
    serializer_class = ProcedureTypeSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'code']

class AppointmentSlotViewSet(viewsets.ModelViewSet):
    queryset = AppointmentSlot.objects.filter(is_available=True)
    serializer_class = AppointmentSlotSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['province', 'police_station', 'procedure_type', 'date']

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by date range if provided
        date_from = self.request.query_params.get('date_from', None)
        date_to = self.request.query_params.get('date_to', None)
        
        if date_from and date_to:
            queryset = queryset.filter(date__range=[date_from, date_to])
        elif date_from:
            queryset = queryset.filter(date__gte=date_from)
        elif date_to:
            queryset = queryset.filter(date__lte=date_to)
        else:
            # Default: show slots for next 30 days
            today = timezone.now().date()
            queryset = queryset.filter(date__range=[today, today + timedelta(days=30)])
            
        return queryset

class LoteStatusViewSet(viewsets.ModelViewSet):
    queryset = LoteStatus.objects.filter(is_active=True)
    serializer_class = LoteStatusSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['police_station']

    @action(detail=False, methods=['get'])
    def latest(self, request):
        # Get latest lote status for each police station
        from django.db.models import Max
        latest_statuses = LoteStatus.objects.values('police_station').annotate(
            latest_id=Max('id')
        ).values_list('latest_id', flat=True)
        
        queryset = LoteStatus.objects.filter(id__in=latest_statuses)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)