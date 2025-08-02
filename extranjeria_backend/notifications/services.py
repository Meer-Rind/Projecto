import os
import firebase_admin
from firebase_admin import credentials, messaging
from django.conf import settings
from .models import UserDevice

class NotificationService:
    def __init__(self):
        # Initialize Firebase app if not already initialized
        if not firebase_admin._apps:
            cred_path = settings.FIREBASE_CREDENTIALS_PATH
            if cred_path and os.path.exists(cred_path):
                cred = credentials.Certificate(cred_path)
                firebase_admin.initialize_app(cred)

    def send_notification(self, user, title, message, data=None, notification_type='system'):
        """
        Send a notification to a user's devices
        """
        if data is None:
            data = {}
            
        # Create database notification
        notification = Notification.objects.create(
            user=user,
            notification_type=notification_type,
            title=title,
            message=message,
            data=data
        )
        
        # Get user's devices
        devices = UserDevice.objects.filter(user=user, fcm_token__isnull=False)
        if not devices.exists():
            return 0
            
        # Prepare message
        message = messaging.MulticastMessage(
            tokens=[device.fcm_token for device in devices],
            notification=messaging.Notification(
                title=title,
                body=message
            ),
            data={
                'notification_id': str(notification.id),
                'type': notification_type,
                **data
            }
        )
        
        # Send message
        try:
            response = messaging.send_multicast(message)
            return response.success_count
        except Exception as e:
            print(f"Error sending notification: {e}")
            return 0

    def send_appointment_notification(self, user, appointment_slot):
        """
        Send notification about available appointment slot
        """
        title = "Nueva cita disponible"
        message = f"Cita disponible para {appointment_slot.procedure_type} en {appointment_slot.police_station}"
        
        data = {
            'appointment_id': str(appointment_slot.id),
            'police_station_id': str(appointment_slot.police_station.id),
            'procedure_type_id': str(appointment_slot.procedure_type.id),
            'date': appointment_slot.date.isoformat(),
            'time': appointment_slot.time.isoformat(),
        }
        
        return self.send_notification(
            user=user,
            title=title,
            message=message,
            data=data,
            notification_type='appointment'
        )

    def send_lote_notification(self, user, lote_status):
        """
        Send notification about lote status update
        """
        title = "Actualización de lote"
        message = f"Nuevo lote disponible en {lote_status.police_station}: {lote_status.current_lote}"
        
        data = {
            'lote_status_id': str(lote_status.id),
            'police_station_id': str(lote_status.police_station.id),
            'current_lote': lote_status.current_lote,
        }
        
        return self.send_notification(
            user=user,
            title=title,
            message=message,
            data=data,
            notification_type='lote'
        )