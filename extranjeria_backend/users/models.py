from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    phone = models.CharField(_('phone number'), max_length=20, blank=True)
    is_verified = models.BooleanField(_('verified'), default=False)
    ad_free = models.BooleanField(_('ad free'), default=False)
    ad_free_purchased_at = models.DateTimeField(_('ad free purchased at'), null=True, blank=True)
    
    # Notification preferences
    receive_appointment_notifications = models.BooleanField(_('receive appointment notifications'), default=True)
    receive_lote_notifications = models.BooleanField(_('receive lote notifications'), default=True)

    class Meta:
        verbose_name = _('user')
        verbose_name_plural = _('users')

    def __str__(self):
        return self.username

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    dni = models.CharField(_('DNI/NIE'), max_length=20, blank=True)
    birth_date = models.DateField(_('birth date'), null=True, blank=True)
    nationality = models.CharField(_('nationality'), max_length=100, blank=True)
    address = models.TextField(_('address'), blank=True)

    class Meta:
        verbose_name = _('user profile')
        verbose_name_plural = _('user profiles')

    def __str__(self):
        return f"Profile of {self.user.username}"

class FamilyMember(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='family_members')
    name = models.CharField(_('name'), max_length=100)
    relation = models.CharField(_('relation'), max_length=50)
    dni = models.CharField(_('DNI/NIE'), max_length=20)
    birth_date = models.DateField(_('birth date'))
    nationality = models.CharField(_('nationality'), max_length=100)

    class Meta:
        verbose_name = _('family member')
        verbose_name_plural = _('family members')

    def __str__(self):
        return f"{self.name} ({self.relation}) for {self.user.username}"