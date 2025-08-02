from django.db import models
from django.utils.translation import gettext_lazy as _
from appointments.models import ProcedureType

class DocumentCategory(models.Model):
    name = models.CharField(_('name'), max_length=100)
    description = models.TextField(_('description'), blank=True)
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('document category')
        verbose_name_plural = _('document categories')
        ordering = ['name']

    def __str__(self):
        return self.name

class Document(models.Model):
    category = models.ForeignKey(DocumentCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='documents')
    procedure_types = models.ManyToManyField(ProcedureType, related_name='documents', blank=True)
    title = models.CharField(_('title'), max_length=200)
    description = models.TextField(_('description'), blank=True)
    file = models.FileField(_('file'), upload_to='documents/')
    is_active = models.BooleanField(_('is active'), default=True)
    created_at = models.DateTimeField(_('created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('updated at'), auto_now=True)

    class Meta:
        verbose_name = _('document')
        verbose_name_plural = _('documents')
        ordering = ['title']

    def __str__(self):
        return self.title

class FormTemplate(models.Model):
    procedure_type = models.ForeignKey(ProcedureType, on_delete=models.CASCADE, related_name='form_templates')
    title = models.CharField(_('title'), max_length=200)
    description = models.TextField(_('description'), blank=True)
    file = models.FileField(_('file'), upload_to='form_templates/')
    is_active = models.BooleanField(_('is active'), default=True)

    class Meta:
        verbose_name = _('form template')
        verbose_name_plural = _('form templates')
        ordering = ['procedure_type', 'title']

    def __str__(self):
        return f"{self.title} for {self.procedure_type}"