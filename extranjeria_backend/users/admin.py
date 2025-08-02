from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserProfile, FamilyMember

class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'

class FamilyMemberInline(admin.TabularInline):
    model = FamilyMember
    extra = 1

class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline, FamilyMemberInline)
    list_display = ('username', 'email', 'phone', 'is_verified', 'ad_free', 'is_staff')
    list_filter = ('is_verified', 'ad_free', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email', 'phone')
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        ('Permissions', {'fields': ('is_active', 'is_verified', 'is_staff', 'is_superuser', 'ad_free', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
        ('Notification Preferences', {'fields': (
            'receive_appointment_notifications', 
            'receive_lote_notifications'
        )}),
    )
    
    def get_inline_instances(self, request, obj=None):
        if not obj:
            return list()
        return super().get_inline_instances(request, obj)

admin.site.register(User, UserAdmin)