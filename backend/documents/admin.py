from django.contrib import admin
from .models import Document, DocumentChunk


class DocumentChunkInline(admin.TabularInline):
    model = DocumentChunk
    extra = 0
    readonly_fields = ['created_at']
    fields = ['order', 'text', 'start_char', 'end_char', 'created_at']


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'uploaded_by', 'is_processed', 'uploaded_at']
    list_filter = ['is_processed', 'organization', 'uploaded_at', 'mime_type']
    search_fields = ['title', 'source_url', 'hash', 'organization__name']
    readonly_fields = ['hash', 'uploaded_at', 'updated_at']
    inlines = [DocumentChunkInline]
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'source_url', 'organization', 'uploaded_by')
        }),
        ('File Info', {
            'fields': ('hash', 'file_size', 'mime_type')
        }),
        ('Processing', {
            'fields': ('is_processed', 'processing_error')
        }),
        ('Timestamps', {
            'fields': ('uploaded_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(DocumentChunk)
class DocumentChunkAdmin(admin.ModelAdmin):
    list_display = ['document', 'order', 'start_char', 'end_char', 'created_at']
    list_filter = ['document__organization', 'created_at']
    search_fields = ['document__title', 'text']
    readonly_fields = ['created_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('document', 'document__organization')