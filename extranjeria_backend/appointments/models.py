from django.db import models
from django.utils.translation import gettext_lazy as _

class Province(models.Model):
    name = models.CharField(_('name'), max_length=100)
    code = models.CharField(_('code'), max_length=10, unique=True)
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('province')
        verbose_name_plural = _('provinces')
        ordering = ['name']

    def __str__(self):
        return self.name

class PoliceStation(models.Model):
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name='police_stations')
    name = models.CharField(_('name'), max_length=100)
    code = models.CharField(_('code'), max_length=10, unique=True)
    address = models.TextField(_('address'), blank=True)
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('police station')
        verbose_name_plural = _('police stations')
        ordering = ['province', 'name']

    def __str__(self):
        return f"{self.name} ({self.province})"

class ProcedureType(models.Model):
    name = models.CharField(_('name'), max_length=100)
    code = models.CharField(_('code'), max_length=20, unique=True)
    description = models.TextField(_('description'), blank=True)
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('procedure type')
        verbose_name_plural = _('procedure types')
        ordering = ['name']

    def __str__(self):
        return self.name

class AppointmentSlot(models.Model):
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name='appointment_slots')
    police_station = models.ForeignKey(PoliceStation, on_delete=models.CASCADE, related_name='appointment_slots')
    procedure_type = models.ForeignKey(ProcedureType, on_delete=models.CASCADE, related_name='appointment_slots')
    date = models.DateField(_('date'))
    time = models.TimeField(_('time'))
    is_available = models.BooleanField(_('is available'), default=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    class Meta:
        verbose_name = _('appointment slot')
        verbose_name_plural = _('appointment slots')
        ordering = ['date', 'time']
        unique_together = ['police_station', 'procedure_type', 'date', 'time']

    def __str__(self):
        return f"{self.procedure_type} at {self.police_station} on {self.date} {self.time}"

class LoteStatus(models.Model):
    police_station = models.ForeignKey(PoliceStation, on_delete=models.CASCADE, related_name='lote_statuses')
    current_lote = models.CharField(_('current lote'), max_length=20)
    last_updated = models.DateTimeField(_('last updated'), auto_now=True)
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('lote status')
        verbose_name_plural = _('lote statuses')
        ordering = ['police_station']

    def __str__(self):
        return f"Lote {self.current_lote} at {self.police_station}"