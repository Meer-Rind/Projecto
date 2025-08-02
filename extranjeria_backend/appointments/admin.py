from django.contrib import admin
from .models import Province, PoliceStation, ProcedureType, AppointmentSlot, LoteStatus

@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'code')

@admin.register(PoliceStation)
class PoliceStationAdmin(admin.ModelAdmin):
    list_display = ('name', 'province', 'code', 'is_active')
    list_filter = ('province', 'is_active')
    search_fields = ('name', 'code', 'address')
    raw_id_fields = ('province',)

@admin.register(ProcedureType)
class ProcedureTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'code')

@admin.register(AppointmentSlot)
class AppointmentSlotAdmin(admin.ModelAdmin):
    list_display = ('date', 'time', 'procedure_type', 'police_station', 'is_available')
    list_filter = ('date', 'procedure_type', 'police_station', 'is_available')
    search_fields = ('procedure_type__name', 'police_station__name')
    raw_id_fields = ('procedure_type', 'police_station')

@admin.register(LoteStatus)
class LoteStatusAdmin(admin.ModelAdmin):
    list_display = ('police_station', 'current_lote', 'last_updated', 'is_active')
    list_filter = ('police_station', 'is_active')
    search_fields = ('police_station__name', 'current_lote')
    raw_id_fields = ('police_station',)