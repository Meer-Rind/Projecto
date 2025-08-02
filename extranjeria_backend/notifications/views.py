from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Notification, UserDevice
from .serializers import NotificationSerializer, UserDeviceSerializer
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone

class NotificationViewSet(viewsets.ModelViewSet):
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user).order_by('-created_at')

    @action(detail=False, methods=['get'])
    def unread(self, request):
        queryset = self.get_queryset().filter(is_read=False)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def mark_as_read(self, request, pk=None):
        notification = self.get_object()
        notification.is_read = True
        notification.save()
        return Response({'status': 'marked as read'})

    @action(detail=False, methods=['post'])
    def mark_all_as_read(self, request):
        updated = Notification.objects.filter(
            user=request.user,
            is_read=False
        ).update(is_read=True)
        return Response({'status': f'{updated} notifications marked as read'})

class UserDeviceViewSet(viewsets.ModelViewSet):
    serializer_class = UserDeviceSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'device_id'

    def get_queryset(self):
        return UserDevice.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Check if device already exists
        device_id = serializer.validated_data.get('device_id')
        device, created = UserDevice.objects.get_or_create(
            device_id=device_id,
            defaults={
                'user': self.request.user,
                'platform': serializer.validated_data.get('platform'),
                'fcm_token': serializer.validated_data.get('fcm_token', '')
            }
        )
        
        if not created:
            device.fcm_token = serializer.validated_data.get('fcm_token', device.fcm_token)
            device.platform = serializer.validated_data.get('platform', device.platform)
            device.save()

    @action(detail=True, methods=['post'])
    def update_token(self, request, device_id=None):
        device = self.get_object()
        fcm_token = request.data.get('fcm_token')
        if fcm_token:
            device.fcm_token = fcm_token
            device.save()
            return Response({'status': 'token updated'})
        return Response({'status': 'no token provided'}, status=status.HTTP_400_BAD_REQUEST)