from django.contrib import admin
from .models import Embedding


@admin.register(Embedding)
class EmbeddingAdmin(admin.ModelAdmin):
    list_display = ['chunk', 'model_name', 'dimension', 'created_at']
    list_filter = ['model_name', 'model_version', 'dimension', 'created_at']
    search_fields = ['chunk__document__title', 'chunk__text', 'model_name']
    readonly_fields = ['dimension', 'created_at']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('chunk', 'model_name', 'model_version')
        }),
        ('Vector Info', {
            'fields': ('vector', 'dimension'),
            'description': 'Vector dimension is automatically calculated from vector length'
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related(
            'chunk', 'chunk__document', 'chunk__document__organization'
        )