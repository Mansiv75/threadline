from django.contrib import admin
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ['actor', 'action', 'target', 'organization', 'ip_address', 'timestamp']
    list_filter = ['action', 'organization', 'timestamp', 'target_content_type']
    search_fields = ['actor__username', 'ip_address', 'meta']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'
    
    fieldsets = (
        ('Action Info', {
            'fields': ('actor', 'action', 'target_content_type', 'target_object_id')
        }),
        ('Context', {
            'fields': ('organization', 'ip_address', 'user_agent')
        }),
        ('Details', {
            'fields': ('meta',)
        }),
        ('Timestamps', {
            'fields': ('timestamp',),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'actor', 'organization', 'target_content_type'
        )
    
    def has_add_permission(self, request):
        # Prevent manual creation of audit logs
        return False
    
    def has_change_permission(self, request, obj=None):
        # Prevent modification of audit logs
        return False
    
    def has_delete_permission(self, request, obj=None):
        # Only allow deletion by superusers
        return request.user.is_superuser