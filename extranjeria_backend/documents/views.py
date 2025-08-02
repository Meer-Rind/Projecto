from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import DocumentCategory, Document, FormTemplate
from .serializers import DocumentCategorySerializer, DocumentSerializer, FormTemplateSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class DocumentCategoryViewSet(viewsets.ModelViewSet):
    queryset = DocumentCategory.objects.filter(is_active=True)
    serializer_class = DocumentCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name']

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.filter(is_active=True)
    serializer_class = DocumentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['category', 'procedure_types']
    search_fields = ['title', 'description']

class FormTemplateViewSet(viewsets.ModelViewSet):
    queryset = FormTemplate.objects.filter(is_active=True)
    serializer_class = FormTemplateSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['procedure_type']