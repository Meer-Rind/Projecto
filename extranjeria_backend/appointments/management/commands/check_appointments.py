from django.core.management.base import BaseCommand
from django.utils import timezone
from appointments.models import AppointmentSlot
from notifications.services import NotificationService
from users.models import User

class Command(BaseCommand):
    help = 'Check for new appointment slots and send notifications'

    def handle(self, *args, **options):
        service = NotificationService()
        users = User.objects.filter(
            is_active=True,
            receive_appointment_notifications=True
        )
        
        # Get new appointment slots (created in the last 5 minutes)
        five_minutes_ago = timezone.now() - timezone.timedelta(minutes=5)
        new_slots = AppointmentSlot.objects.filter(
            created_at__gte=five_minutes_ago,
            is_available=True
        )
        
        if not new_slots.exists():
            self.stdout.write(self.style.SUCCESS('No new appointment slots found'))
            return
            
        self.stdout.write(f"Found {new_slots.count()} new appointment slots")
        
        total_sent = 0
        for slot in new_slots:
            for user in users:
                count = service.send_appointment_notification(user, slot)
                total_sent += count
                
        self.stdout.write(self.style.SUCCESS(f'Sent {total_sent} notifications'))