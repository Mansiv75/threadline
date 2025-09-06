from django.contrib import admin
from .models import SavedQuery, Alert


@admin.register(SavedQuery)
class SavedQueryAdmin(admin.ModelAdmin):
    list_display = ['name', 'organization', 'created_by', 'schedule', 'is_active', 'last_run', 'run_count']
    list_filter = ['schedule', 'is_active', 'organization', 'created_at', 'last_run']
    search_fields = ['name', 'query_text', 'organization__name', 'created_by__username']
    readonly_fields = ['last_run', 'run_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'query_text', 'organization', 'created_by')
        }),
        ('Vector Search', {
            'fields': ('vector', 'alert_threshold', 'max_results')
        }),
        ('Scheduling', {
            'fields': ('schedule', 'is_active', 'next_run')
        }),
        ('Statistics', {
            'fields': ('last_run', 'run_count'),
            'classes': ('collapse',)
        }),
        ('Additional', {
            'fields': ('metadata',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('organization', 'created_by')


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['saved_query', 'match_document', 'score', 'severity', 'is_read', 'sent_at']
    list_filter = ['severity', 'is_read', 'sent_at', 'saved_query__organization']
    search_fields = ['saved_query__name', 'match_document__title', 'read_by__username']
    readonly_fields = ['sent_at', 'read_at']
    
    fieldsets = (
        ('Alert Info', {
            'fields': ('saved_query', 'match_document', 'match_chunk')
        }),
        ('Match Details', {
            'fields': ('score', 'severity')
        }),
        ('Status', {
            'fields': ('is_read', 'read_by', 'read_at')
        }),
        ('Additional', {
            'fields': ('metadata',)
        }),
        ('Timestamps', {
            'fields': ('sent_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'saved_query', 'saved_query__organization', 'match_document', 
            'match_chunk', 'read_by'
        )