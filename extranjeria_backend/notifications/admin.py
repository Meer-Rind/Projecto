from django.contrib import admin
from .models import Notification, UserDevice

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user', 'notification_type', 'title', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('user__username', 'title', 'message')
    raw_id_fields = ('user',)
    date_hierarchy = 'created_at'

@admin.register(UserDevice)
class UserDeviceAdmin(admin.ModelAdmin):
    list_display = ('user', 'device_id', 'platform', 'last_active')
    list_filter = ('platform',)
    search_fields = ('user__username', 'device_id')
    raw_id_fields = ('user',)