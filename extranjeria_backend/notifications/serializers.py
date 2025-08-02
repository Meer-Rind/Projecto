from rest_framework import serializers
from .models import Notification, UserDevice

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'notification_type', 'title', 'message', 'is_read', 'created_at', 'data']
        read_only_fields = ['created_at']

class UserDeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserDevice
        fields = ['id', 'device_id', 'fcm_token', 'platform', 'last_active']
        read_only_fields = ['last_active']