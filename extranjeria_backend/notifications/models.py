from django.db import models
from django.utils.translation import gettext_lazy as _
from users.models import User

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('appointment', _('Appointment Available')),
        ('lote', _('Lote Update')),
        ('system', _('System Notification')),
        ('promo', _('Promotional')),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(_('type'), max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(_('title'), max_length=100)
    message = models.TextField(_('message'))
    is_read = models.BooleanField(_('is read'), default=False)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    data = models.JSONField(_('data'), default=dict, blank=True)

    class Meta:
        verbose_name = _('notification')
        verbose_name_plural = _('notifications')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.notification_type} notification for {self.user.username}"

class UserDevice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='devices')
    device_id = models.CharField(_('device ID'), max_length=255, unique=True)
    fcm_token = models.CharField(_('FCM token'), max_length=255, blank=True)
    platform = models.CharField(_('platform'), max_length=20)
    last_active = models.DateTimeField(_('last active'), auto_now=True)

    class Meta:
        verbose_name = _('user device')
        verbose_name_plural = _('user devices')

    def __str__(self):
        return f"{self.platform} device for {self.user.username}"