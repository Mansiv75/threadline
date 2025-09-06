from django.contrib import admin
from .models import IngestionJob


@admin.register(IngestionJob)
class IngestionJobAdmin(admin.ModelAdmin):
    list_display = ['type', 'organization', 'status', 'created_by', 'started_at', 'finished_at', 'duration_display']
    list_filter = ['type', 'status', 'organization', 'created_at', 'started_at']
    search_fields = ['organization__name', 'created_by__username', 'error_message']
    readonly_fields = ['created_at', 'updated_at', 'duration_display']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('type', 'status', 'organization', 'created_by')
        }),
        ('Timing', {
            'fields': ('started_at', 'finished_at', 'duration_display')
        }),
        ('Progress', {
            'fields': ('documents_processed', 'documents_failed')
        }),
        ('Details', {
            'fields': ('logs', 'metadata', 'error_message')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def duration_display(self, obj):
        duration = obj.duration
        if duration:
            return str(duration)
        return '-'
    duration_display.short_description = 'Duration'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('organization', 'created_by')