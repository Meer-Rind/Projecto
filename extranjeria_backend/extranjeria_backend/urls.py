from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

from appointments import views as appointment_views
from users import views as user_views
from notifications import views as notification_views
from documents import views as document_views

schema_view = get_schema_view(
   openapi.Info(
      title="Extranjería Appointment API",
      default_version='v1',
      description="API for Extranjería Appointment App",
   ),
   public=True,
   permission_classes=[permissions.AllowAny],
)

router = routers.DefaultRouter()
router.register(r'provinces', appointment_views.ProvinceViewSet)
router.register(r'police-stations', appointment_views.PoliceStationViewSet)
router.register(r'procedure-types', appointment_views.ProcedureTypeViewSet)
router.register(r'appointment-slots', appointment_views.AppointmentSlotViewSet)
router.register(r'lote-status', appointment_views.LoteStatusViewSet)
router.register(r'users', user_views.UserViewSet)
router.register(r'profile', user_views.UserProfileViewSet, basename='profile')
router.register(r'family-members', user_views.FamilyMemberViewSet, basename='family-members')
router.register(r'notifications', notification_views.NotificationViewSet, basename='notifications')
router.register(r'devices', notification_views.UserDeviceViewSet, basename='devices')
router.register(r'document-categories', document_views.DocumentCategoryViewSet)
router.register(r'documents', document_views.DocumentViewSet)
router.register(r'form-templates', document_views.FormTemplateViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),
    path('api/auth/', include('dj_rest_auth.urls')),
    
    # Swagger/OpenAPI docs
    path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]