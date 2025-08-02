from django.contrib import admin
from .models import DocumentCategory, Document, FormTemplate

@admin.register(DocumentCategory)
class DocumentCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'created_at')
    list_filter = ('category', 'is_active', 'created_at')
    search_fields = ('title', 'description')
    filter_horizontal = ('procedure_types',)
    raw_id_fields = ('category',)

@admin.register(FormTemplate)
class FormTemplateAdmin(admin.ModelAdmin):
    list_display = ('title', 'procedure_type', 'is_active')
    list_filter = ('procedure_type', 'is_active')
    search_fields = ('title', 'description')
    raw_id_fields = ('procedure_type',)