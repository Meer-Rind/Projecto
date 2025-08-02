from rest_framework import serializers
from .models import DocumentCategory, Document, FormTemplate
from appointments.serializers import ProcedureTypeSerializer

class DocumentCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DocumentCategory
        fields = ['id', 'name', 'description', 'is_active']

class DocumentSerializer(serializers.ModelSerializer):
    procedure_types = ProcedureTypeSerializer(many=True, read_only=True)
    
    class Meta:
        model = Document
        fields = ['id', 'category', 'procedure_types', 'title', 'description', 'file', 'is_active', 'created_at']
        read_only_fields = ['created_at']

class FormTemplateSerializer(serializers.ModelSerializer):
    procedure_type = ProcedureTypeSerializer(read_only=True)
    
    class Meta:
        model = FormTemplate
        fields = ['id', 'procedure_type', 'title', 'description', 'file', 'is_active']