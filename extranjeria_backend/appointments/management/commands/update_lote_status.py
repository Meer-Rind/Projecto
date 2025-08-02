from django.core.management.base import BaseCommand
from django.utils import timezone
from appointments.models import LoteStatus
from notifications.services import NotificationService
from users.models import User

class Command(BaseCommand):
    help = 'Update lote status and send notifications'

    def handle(self, *args, **options):
        service = NotificationService()
        users = User.objects.filter(
            is_active=True,
            receive_lote_notifications=True
        )
        
        # Get latest lote status updates (updated in the last 5 minutes)
        five_minutes_ago = timezone.now() - timezone.timedelta(minutes=5)
        updated_lotes = LoteStatus.objects.filter(
            last_updated__gte=five_minutes_ago,
            is_active=True
        )
        
        if not updated_lotes.exists():
            self.stdout.write(self.style.SUCCESS('No lote status updates found'))
            return
            
        self.stdout.write(f"Found {updated_lotes.count()} lote status updates")
        
        total_sent = 0
        for lote in updated_lotes:
            for user in users:
                count = service.send_lote_notification(user, lote)
                total_sent += count
                
        self.stdout.write(self.style.SUCCESS(f'Sent {total_sent} notifications'))