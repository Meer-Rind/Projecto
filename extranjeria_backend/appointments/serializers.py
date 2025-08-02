from rest_framework import serializers
from .models import Province, PoliceStation, ProcedureType, AppointmentSlot, LoteStatus

class ProvinceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Province
        fields = ['id', 'name', 'code', 'is_active']

class PoliceStationSerializer(serializers.ModelSerializer):
    province = ProvinceSerializer(read_only=True)
    
    class Meta:
        model = PoliceStation
        fields = ['id', 'province', 'name', 'code', 'address', 'is_active']

class ProcedureTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcedureType
        fields = ['id', 'name', 'code', 'description', 'is_active']

class AppointmentSlotSerializer(serializers.ModelSerializer):
    police_station = PoliceStationSerializer(read_only=True)
    procedure_type = ProcedureTypeSerializer(read_only=True)
    
    class Meta:
        model = AppointmentSlot
        fields = ['id', 'province', 'police_station', 'procedure_type', 'date', 'time', 'is_available']

class LoteStatusSerializer(serializers.ModelSerializer):
    police_station = PoliceStationSerializer(read_only=True)
    
    class Meta:
        model = LoteStatus
        fields = ['id', 'police_station', 'current_lote', 'last_updated']